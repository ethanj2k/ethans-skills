"""Render the film straight to 4K (3840x2160, 30 fps) from cuts/film.json: no Tesseract, so no background flash frames.

usage: python render4k.py          (resumable: one encoded segment per chapter, kept when its frame count is right)
- each shot: decoded from the raw 4K clip with -ss/-t, slow-motion conform (setpts) for speed < 1, scale (lanczos),
  fps=30, a gentle per-shot exposure balance (tone curve on the median, measured on a low-res pass), and exactly
  N frames, where N follows from rounding the film clock (no drift). A short decode is padded by holding its last frame.
- compositing in numpy: fade from black (0.8 s) at the start, to black over the last 3 s, the film title
  (centred, soft scrim) and place titles (lower left), all with smooth opacity curves
- raw frames are piped into libx264 (CRF 18, High@5.1, bt709 TV range tagged on input AND output)
- final: segments concatenated, the film stem muxed as AAC 256k -> project.json "out" (default exports/final/<film> (4K).mp4)
- per-shot extra filters from project.json "per_shot": {"clip": {"vf_post": ["deflicker=mode=pm:size=15"]}}
- x264 preset from project.json "preset" or $RENDER_PRESET (default medium; every segment of one film must match)
Long jobs: run it detached; progress in logs/render4k.log; holds a fvm.Lock per segment; waits when RAM is low.
"""
import json, os, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WORK = Path(__file__).resolve().parent
sys.path.insert(0, str(WORK))
import fvm
import project

W, H, FPS = 3840, 2160, 30
YS = W * H
FS = YS * 3 // 2
LOW = fvm.low_priority()
OUT = project.OUT
SEGDIR = WORK / "scratch4k"
TAGS = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv"]
LOG = None


def log(*a):
    global LOG
    if LOG is None:
        (WORK / "logs").mkdir(exist_ok=True)
        LOG = open(WORK / "logs" / "render4k.log", "a", encoding="utf-8")
    print(time.strftime("%H:%M:%S"), *a, file=LOG, flush=True)


# ---------------------------------------------------------------- exposure balance (natural, gentle)
def balance(clip, a, b, speed):
    """A curves filter that moves a clearly dark/bright shot's median luma toward 0.46 (capped), or None."""
    n, ys = 4, []
    for k in range(n):
        t = a + (b - a) * (k + 0.5) / n
        raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", "%.3f" % t, "-i", str(fvm.raw_clip(clip)), "-frames:v", "1",
                              "-vf", "scale=320:180,format=gray", "-f", "rawvideo", "-"], capture_output=True, **LOW).stdout
        if len(raw) == 320 * 180:
            ys.append(np.frombuffer(raw, np.uint8))
    if not ys:
        return None
    y = np.concatenate(ys).astype(np.float32)
    med = float(np.median((y - 16) / 219).clip(0.02, 0.98))
    if 0.36 <= med <= 0.66:
        return None
    target = 0.42 if med < 0.36 else 0.55
    gamma = float(np.clip(np.log(target) / np.log(med), 0.92, 1.35))   # lift dark shots; only tame very bright ones a little (out = in ** (1/gamma))
    pts = " ".join("%.3f/%.3f" % (x, x ** (1 / gamma)) for x in (0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0))
    return "curves=all='%s'" % pts


def shot_cmd(s, n, curve):
    clip, a, b, sp = s["clip"], s["in"], s["out"], s.get("speed", 1.0)
    dur = b - a
    vf = (fvm.phone_vf(s) if fvm.is_phone(clip) else []) + ["scale=%d:%d:flags=lanczos" % (W, H)]   # phone: HLG tone-map + 16:9 band
    if sp < 0.99:
        vf.append("setpts=PTS/%g" % sp)
    vf += ["fps=%d" % FPS, "format=yuv420p"]
    if curve:
        vf.append(curve)
    vf += list(project.PER_SHOT.get(clip, {}).get("vf_post") or [])   # 8-bit filters, e.g. deflicker on pumping exposure
    vf.append("tpad=stop_mode=clone:stop_duration=2")      # never run short: hold the last frame
    return ["ffmpeg", "-nostdin", "-loglevel", "error", "-threads", "4", "-ss", "%.3f" % a, "-t", "%.3f" % (dur + 0.5),
            "-i", str(fvm.raw_clip(clip)), "-map", "0:v:0", "-vf", ",".join(vf), "-frames:v", str(n),
            "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"]


# ---------------------------------------------------------------- text + fades
def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def text_mask(text, size, xy=None, anchor="mm"):
    im = Image.new("L", (W, H), 0)
    f = ImageFont.truetype(str(project.FONT), size)
    d = ImageDraw.Draw(im)
    d.text(xy or (W // 2, H // 2), text, font=f, fill=255, anchor=anchor)
    a = np.asarray(im, np.float32) / 255
    rows = np.where(a.any(1))[0]
    r0, r1 = max(int(rows.min()) // 2 * 2 - 40, 0), min((int(rows.max()) // 2 + 1) * 2 + 40, H)
    a = a[r0:r1]
    # soft shadow: blurred copy, slightly offset
    sh = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(10)),
                    np.float32) / 255
    sh = np.roll(sh, (4, 4), axis=(0, 1))
    return r0, r1, a, sh


def cards(film):
    out = []
    for s in film["shots"]:
        for key, size, xy, anchor in (("title", 264, None, "mm"), ("place_title", 150, (300, 1820), "ls")):
            c = s.get(key)
            if c:
                r0, r1, a, sh = text_mask(c["text"], size, xy, anchor)
                out.append({"t": s["g_at"] + c.get("at", 0.0), "d": c.get("d", 5.0), "r0": r0, "r1": r1, "a": a, "sh": sh,
                            "scrim": key == "title"})
    return out


def composite(buf, t, total, CARDS):
    black = 0.0
    if t < 0.8:
        black = 1 - ease(t / 0.8)
    if t > total - 3.0:
        black = max(black, ease((t - (total - 3.0)) / 3.0))
    act = [(c, ease(min((t - c["t"]) / 0.7, (c["t"] + c["d"] - t) / 0.7))) for c in CARDS if c["t"] <= t < c["t"] + c["d"]]
    if black <= 0 and not act:
        return buf
    f = np.frombuffer(bytes(buf), np.uint8).copy()
    Y = f[:YS].reshape(H, W)
    C = f[YS:].reshape(2, H // 2, W // 2)
    for c, op in act:
        r0, r1 = c["r0"], c["r1"]
        y = Y[r0:r1].astype(np.float32)
        if c["scrim"]:                                   # gentle full-frame darkening behind the film title
            Y[:] = np.clip(np.rint(16 + (Y.astype(np.float32) - 16) * (1 - 0.28 * op)), 0, 255)
            y = Y[r0:r1].astype(np.float32)
        sh = c["sh"] * 0.55 * op
        y = y * (1 - sh) + 16 * sh                       # shadow
        al = c["a"] * op
        Y[r0:r1] = np.clip(np.rint(y * (1 - al) + 235 * al), 0, 255)
        ac = c["a"].reshape((r1 - r0) // 2, 2, W // 2, 2).mean(axis=(1, 3)) * op
        cc = C[:, r0 // 2:r1 // 2].astype(np.float32)
        C[:, r0 // 2:r1 // 2] = np.clip(np.rint(cc * (1 - ac) + 128 * ac), 0, 255)
    if black > 0:
        Y[:] = np.clip(np.rint(16 + (Y.astype(np.float32) - 16) * (1 - black)), 0, 255)
        C[:] = np.clip(np.rint(128 + (C.astype(np.float32) - 128) * (1 - black)), 0, 255)
    return f.tobytes()


def nframes(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    try:
        return int(r.stdout.strip())
    except ValueError:
        return -1


def wait_ram():
    w = 0
    while fvm.free_gb() < 1.5:
        if w % 60 == 0:
            log("  low RAM (%.1f GB free), waiting" % fvm.free_gb())
        time.sleep(5); w += 5


def main():
    film = json.load(open(WORK / "cuts" / "film.json", encoding="utf-8"))
    total = film["total"]
    shots = film["shots"]
    F0 = [round(s["g_at"] * FPS) for s in shots] + [round(total * FPS)]
    for i, s in enumerate(shots):
        s["_n"] = F0[i + 1] - F0[i]
    SEGDIR.mkdir(exist_ok=True)
    cache = WORK / "checks" / "balance.json"
    bal = json.load(open(cache)) if cache.exists() else {}
    for s in shots:
        k = "%s|%.3f|%.3f" % (s["clip"], s["in"], s["out"])
        if k not in bal:
            bal[k] = balance(s["clip"], s["in"], s["out"], s.get("speed", 1.0))
            json.dump(bal, open(cache, "w"), indent=0)
    CARDS = cards(film)
    segs = []
    for ch in sorted({s["ch"] for s in shots}):
        idx = [i for i, s in enumerate(shots) if s["ch"] == ch]
        want = sum(shots[i]["_n"] for i in idx)
        out = SEGDIR / ("seg_%d.mp4" % ch)
        segs.append(out)
        if out.exists() and nframes(out) == want:
            log("ch%d done already (%d frames)" % (ch, want)); continue
        with fvm.Lock("render4k-ch%d" % ch, 2500):
            tmp = SEGDIR / ("seg_%d.tmp.mp4" % ch)
            enc = ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "%dx%d" % (W, H),
                   "-framerate", str(FPS), *TAGS, "-i", "pipe:0", "-c:v", "libx264", "-threads", "6", "-preset", project.PRESET, "-crf", "18",
                   "-profile:v", "high", "-level:v", "5.1", "-maxrate", "80M", "-bufsize", "160M", "-pix_fmt", "yuv420p", *TAGS, str(tmp)]
            e = subprocess.Popen(enc, stdin=subprocess.PIPE, stderr=open(WORK / "logs" / "render4k_encoder.log", "a"), **LOW)
            t0 = time.time(); written = 0
            buf = bytearray(FS)
            for i in idx:
                s = shots[i]
                wait_ram()
                k = "%s|%.3f|%.3f" % (s["clip"], s["in"], s["out"])
                d = subprocess.Popen(shot_cmd(s, s["_n"], bal.get(k)), stdout=subprocess.PIPE,
                                     stderr=open(WORK / "logs" / "render4k_dec.log", "a"), **LOW, bufsize=0)
                for j in range(s["_n"]):
                    mv = memoryview(buf); got = 0
                    while got < FS:
                        r = d.stdout.readinto(mv[got:])
                        if not r:
                            raise RuntimeError("shot %d (%s): decoder ended at frame %d of %d" % (s["shot"], s["clip"], j, s["_n"]))
                        got += r
                    e.stdin.write(composite(buf, (F0[i] + j) / FPS, total, CARDS))
                    written += 1
                d.stdout.close(); d.wait()
                log("ch%d shot %3d %-32s %4d frames (film %6d/%d) %.2f fps" % (ch, s["shot"], s["clip"][-24:], s["_n"], F0[i + 1], F0[-1],
                                                                             written / (time.time() - t0)))
            e.stdin.close()
            rc = e.wait()
            got = nframes(tmp)
            if rc or got != want:
                raise RuntimeError("ch%d: encoder rc %s, %d frames (want %d)" % (ch, rc, got, want))
            os.replace(tmp, out)
            log("ch%d written: %d frames" % (ch, want))
    stem = fvm.SRC / "audio" / "film_stem_norm.wav"
    lst = SEGDIR / "concat.txt"
    lst.write_text("".join("file '%s'\n" % str(p).replace("\\", "/") for p in segs), encoding="utf-8")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_name("final.tmp.mp4")
    with fvm.Lock("render4k-mux", 500):
        fvm.ff("-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(stem), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
               "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-metadata", "title=" + project.FILM, "-movflags", "+faststart", str(tmp))
    got = nframes(tmp)
    if got != F0[-1]:
        raise RuntimeError("final has %d frames, want %d" % (got, F0[-1]))
    os.replace(tmp, OUT)
    log("final written", OUT, got, "frames")
    log("DONE")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        log("FAILED", traceback.format_exc())
        raise
