"""Camera-jolt detector (sudden repositions / bumps / jerky pan changes INSIDE a shot).

usage: python jolts.py CLIP IN OUT [--json]          check a source range before using it (picker / fixer tool)
       python jolts.py --film FILM.mp4 FILM.json [--out checks\\jolts_film.json]   scan a rendered film

Why: motion_timeline.py samples at 10 fps and smooths over ~1 s, and only judges a shot's ends (settled out-point,
matching directions across a cut). An operator reframing mid-take (static -> 0.2 s shove -> static, or a pan that
lurches) passes it, and viewers see it as a jolt. This measures the global frame shift at the clip's own frame
rate (320 px grey, phase correlation, no smoothing beyond 3 frames) and flags a jolt where the camera speed changes
abruptly: the 3-frame speed jumps by more than JUMP (% of frame width per frame) within 3 frames and the change is
large relative to the shot's own steady motion (> 3x its median). A range is clean when it has no jolt.
Thresholds were calibrated on event footage (an operator shove went 0.02 -> 0.23 %/frame in 2 frames; lurching
handheld pans) against shots that read smooth (median 0.01-0.07 %/frame, slow drone/follow moves <= 0.1 change).
"""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
import cv2

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lowprio import low_priority

W, H = 320, 180
JUMP = 0.08            # % width per frame change of the 3-frame speed within 3 frames
SINGLE = 0.35          # a lone 1-frame spike this big is a bump
MARGIN = 2             # frames ignored at each end of a range (cuts, decode seek)


def shifts(src, a=None, b=None, fps=None):
    """Per-frame (speed %width/frame, response) for src [a, b) at its own frame rate (or fps)."""
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error", "-threads", "2"]
    if a is not None:
        cmd += ["-ss", "%.3f" % a, "-t", "%.3f" % (b - a)]
    vf = ("fps=%s," % fps if fps else "") + "scale=%d:%d,format=gray" % (W, H)
    cmd += ["-i", str(src), "-vf", vf, "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, **low_priority(idle=True))
    win = cv2.createHanningWindow((W, H), cv2.CV_32F)
    prev, sp, rs = None, [], []
    while True:
        buf = p.stdout.read(W * H)
        if len(buf) < W * H:
            break
        f = np.frombuffer(buf, np.uint8).reshape(H, W).astype(np.float32)
        if prev is None:
            sp.append(0.0); rs.append(1.0)
        else:
            (dx, dy), r = cv2.phaseCorrelate(prev, f, win)
            sp.append(100.0 * float(np.hypot(dx, dy)) / W); rs.append(r)
        prev = f
    p.wait()
    return np.array(sp), np.array(rs)


def detect(sp, rs, fps):
    """Jolts in one continuous shot's per-frame speeds: list of (frame, size)."""
    sp = sp.copy()
    sp[rs < 0.05] = np.nan                      # flash / blur / no match: unknown
    n = len(sp)
    if n < 2 * MARGIN + 4:
        return []
    good = np.nan_to_num(sp, nan=0.0)
    s3 = np.convolve(good, np.ones(3) / 3, "same")
    base = float(np.median(s3[MARGIN:n - MARGIN]))
    out, last = [], -99
    for i in range(MARGIN + 3, n - MARGIN):
        ch = abs(s3[i] - s3[i - 3])
        big = ch > max(JUMP, 3 * base)
        spike = good[i] > max(SINGLE, 6 * base) and good[i - 1] < good[i] / 3 and (i + 1 >= n or good[i + 1] < good[i] / 3)
        if (big or spike) and i - last > int(0.4 * fps):
            out.append((i, round(float(max(ch, good[i] if spike else 0)), 3)))
            last = i
    return out


def check_range(clip, a, b):
    from strip import resolve
    src = resolve(clip)
    sp, rs = shifts(src, a, b)
    fps = len(sp) / max(1e-6, (b - a))
    return [{"t": round(a + i / fps, 2), "size": s} for i, s in detect(sp, rs, fps)], sp


def film_scan(mp4, fj, out):
    film = json.load(open(fj, encoding="utf-8"))
    fps = film.get("fps", 25)
    cache = Path(out).with_suffix(".npz")
    if cache.exists():
        z = np.load(cache); sp, rs = z["sp"], z["resp"]
    else:
        sp, rs = shifts(mp4)
        np.savez(cache, sp=sp, resp=rs)
    hits = []
    for s in film["shots"]:
        f0, f1 = round(s["g_at"] * fps), round((s["g_at"] + s["screen_s"]) * fps)
        for i, size in detect(sp[f0:f1], rs[f0:f1], fps):
            t = (f0 + i) / fps
            hits.append({"t": round(t, 2), "ch": s["ch"], "shot": s.get("shot"), "clip": s.get("clip"),
                         "src_t": round(s.get("in", 0) + (t - s["g_at"]) * s.get("speed", 1.0), 2),
                         "in": s.get("in"), "out": s.get("out"), "size": size})
    Path(out).write_text(json.dumps(hits, indent=1), encoding="utf-8")
    return hits


def main():
    a = sys.argv[1:]
    if a and a[0] == "--film":
        out = next((a[i + 1] for i, x in enumerate(a) if x == "--out"), str(Path(a[2]).with_name("jolts_film.json")))
        hits = film_scan(a[1], a[2], out)
        by = {}
        for h in hits:
            by.setdefault(h["ch"], []).append(h)
        print("%d jolts -> %s" % (len(hits), out))
        for ch, hs in sorted(by.items()):
            print("  ch%s: %d jolts in %d shots" % (ch, len(hs), len({h["shot"] for h in hs})))
        return
    clip, s, e = a[0], float(a[1]), float(a[2])
    js, sp = check_range(clip, s, e)
    if "--json" in a:
        print(json.dumps({"clip": clip, "in": s, "out": e, "clean": not js, "jolts": js}))
    else:
        print("%s %.2f-%.2f: %s" % (clip, s, e, "CLEAN" if not js else "%d jolt(s)" % len(js)))
        for j in js:
            print("  jolt at %.2f (speed change %.2f %%/frame)" % (j["t"], j["size"]))


if __name__ == "__main__":
    main()
