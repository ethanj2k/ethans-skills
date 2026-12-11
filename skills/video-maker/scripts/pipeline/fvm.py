"""fvm: shared film helpers, plus a Tesseract (tsrct) build of one part from a JSON cut list (the fallback render path;
render4k.py renders straight to 4K with FFmpeg and is the main path).

usage: python fvm.py <cutlist.json> [--review-only]

Footage comes from project.json "raw" (clip = full file name); dji_fly_* = drone exports (30 fps); IMG_* = portrait
phone clips in sources/phone/. Slow motion = frame conform of 60 fps camera footage. The audio is usually ONE pre-made
film stem sliced per part (cut["mix"]), so video layers are muted. Every heavy job holds a Lock and runs at low priority.

Cut list (all times in seconds):
{
 "id": "ch04", "title": "The beach", "out": "04 The beach",
 "fade_in": 0.6, "fade_out": 0.8,              # from/to black at the chapter edges
 "shots": [                                   # played back to back
   {"clip": "C0001.MP4", "in": 24.0, "out": 31.4,    # original-clip seconds
    "speed": 1.0,          # 1 = real; <1 slow motion (frame conform of 60 fps footage)
    "crop": [1.4, 0.5, 0.45],   # zoom (>=1, from 4K) + centre x/y as 0-1 fractions
    "stab": false, "grade": {"b": 0.0, "c": 1.0, "s": 1.0, "g": 1.0, "warm": 0.0},
    "denoise": false, "pushin": 1.06,  # end zoom for a slow push-in (optional)
    "vol": 0.0,            # the clip's own sound under everything (0 = muted; "norm": LUFS target instead)
    "norm": null, "xfade": 0.0, "note": "..."},
   {"photo": 816, "dur": 3.0, "pushin": 1.08, "grade": {...}}
 ],
 "audio": [                                   # independent audio layers
   {"src": "memo:Voice memo 1" | "music:1_first_song" | "clip:C0002.MP4", "in": 1790.0, "out": 1830.0,
    "t": 12.3,  or  "shot": 4, "offset": 0.0,   # where it starts on the chapter clock
    "norm": -16, "gain_db": 0, "fade": [0.3, 0.5], "denoise": false,
    "duck": [[t0, t1, -18], ...],        # chapter-clock windows, dB relative, 0.4 s ramps
    "af": "volume=8dB,alimiter=..."}     # optional extra ffmpeg filter chain (applied after denoise)
 ],
 "cards": [{"style": "chapter|lower|caption|title|credits", "text": "...", "sub": "...",
            "t": 0.5, "d": 3.0}],
 "subs":  [{"t": 1.0, "d": 2.5, "text": "..."}]     # -> exports/<out>.srt (never burned in)
}
"""
import csv, hashlib, json, math, os, shutil, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import project
from lowprio import low_priority, free_gb, pid_alive

TSRCT = os.environ.get("TSRCT") or shutil.which("tsrct")   # Tesseract CLI, only needed for the tsrct build path
RAW = project.RAW
COORD = Path(os.environ.get("VIDEO_LOCK_DIR") or project.P.get("lock_dir") or (project.ROOT.parent / ".coord"))
WORK = project.WORK
ROOT = project.ROOT                # the pipeline lives in <project>/.work/<version>/
SRC = ROOT / "sources"
CHAP = ROOT / "parts"
EXPORTS = ROOT / "exports"
CHECKS = WORK / "checks"
FONTS = WORK / "fonts"
W, H, FPS = 1920, 1080, 30
OVER = 1.10                     # push-in sources are rendered this much oversize
SERIF = ("DM Serif Display", "Italic")
SANS = ("Poppins", "Medium")


# ---------------------------------------------------------------- utilities
def sh(cmd, cwd=None, quiet=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       **low_priority())
    if r.returncode:
        raise RuntimeError("%s failed:\n%s" % (cmd[0], (r.stderr or r.stdout)[-2500:]))
    return r.stdout


def ff(*args, cwd=None):
    return sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *args], cwd=cwd)


def tsrct(*args):
    if not TSRCT:
        raise RuntimeError("Tesseract CLI not found: put tsrct on PATH or set TSRCT to its full path")
    return sh([TSRCT, *args]).strip()


def key(*parts):
    return hashlib.sha1(json.dumps(parts, sort_keys=True, default=str).encode()).hexdigest()[:12]


def ms(s):
    return int(round(s * 1000))


def db2lin(db):
    return 10 ** (db / 20)


def true_peak(path):
    """True peak in dBTP from ffmpeg's ebur128 filter (None if it can't be measured)."""
    out = subprocess.run(["ffmpeg", "-nostdin", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    tail = out[out.rfind("True peak:"):] if "True peak:" in out else ""
    for line in tail.splitlines():
        if line.strip().startswith("Peak:"):
            v = line.split()[1]
            return None if v in ("-inf", "nan") else float(v)
    return None


def lufs(path, a=None, b=None):
    args = []
    if a is not None:
        args += ["-ss", "%.3f" % a]
    if b is not None:
        args += ["-to", "%.3f" % b]
    out = subprocess.run(["ffmpeg", "-nostdin", *args, "-i", str(path), "-vn", "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    for line in out.splitlines()[::-1]:
        if line.strip().startswith("I:"):
            v = line.split()[1]
            return None if v in ("-inf", "nan") else float(v)
    return None


PHONE = project.PHONE                  # portrait iPhone clips (1080x1920 after rotation; some HLG HDR)
HLG_TONEMAP = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"


def is_phone(clip):
    return clip.upper().startswith("IMG_")


def phone_hdr(clip):
    import csv as _csv
    inv = WORK / "phone_inventory.csv"
    if not inv.exists():
        return False
    for r in _csv.DictReader(open(inv, encoding="utf-8")):
        if r["name"] == clip:
            return r["hdr"] == "hlg"
    return False


def phone_vf(s):
    """16:9 band out of the portrait frame: 1080x608 centred at phone_y (0 top .. 1 bottom), tone-mapped if HLG."""
    y = min(max(s.get("phone_y", 0.5) * 1920 - 304, 0), 1920 - 608)
    return ([HLG_TONEMAP] if phone_hdr(s["clip"]) else []) + ["crop=1080:608:0:%d" % (int(y) // 2 * 2)]


def raw_clip(clip):
    if is_phone(clip):
        return PHONE / clip
    p = project.raw_dir() / clip
    if not p.exists():
        raise FileNotFoundError(p)
    return p


def audio_src(src):
    kind, name = src.split(":", 1)
    if kind == "music":
        hits = sorted((ROOT / "music").glob(name + " *.wav")) + sorted((ROOT / "music").glob(name + ".wav"))
        if not hits:
            raise FileNotFoundError("music " + name)
        return hits[0]
    if kind == "clip":
        return raw_clip(name)
    if kind == "memo":                                 # voice memos / external recorder audio in sources/memos/
        hits = sorted((ROOT / "sources" / "memos").glob(name + ".*"))
        if not hits:
            raise FileNotFoundError("memo " + name)
        return hits[0]
    raise ValueError(src)


class Lock:
    """Shared-machine lock for heavy jobs (<lock dir>/*.lock, JSON with pid/task/est_mb).

    The lock dir is $VIDEO_LOCK_DIR, project.json "lock_dir", or .coord/ beside the project folder; point several
    projects (or agents) at the same dir so they share one budget.
    - at most MAX_JOBS heavy jobs at once (project.json "max_jobs", default 4)
    - free RAM must stay >= FLOOR_GB after this job's estimate
    - locks whose pid is dead are stale and removed
    - a PAUSE file in the lock dir holds new jobs (e.g. while a big copy runs)
    """
    FLOOR_GB = 3.0
    MAX_JOBS = int(project.P.get("max_jobs", 4))

    def __init__(self, task, est_mb=1000):
        self.task = "".join(c if c.isalnum() or c in "-_" else "_" for c in task)[:60]
        self.est = est_mb

    def __enter__(self):
        COORD.mkdir(parents=True, exist_ok=True)
        waited = 0
        while True:
            n = 0
            for f in COORD.glob("*.lock"):
                try:
                    pid = json.loads(f.read_text(encoding="utf-8-sig") or "{}").get("pid")
                except Exception:
                    pid = None
                if pid and not pid_alive(pid):
                    f.unlink(missing_ok=True)
                    continue
                n += 1
            if (not (COORD / "PAUSE").exists() and n < self.MAX_JOBS
                    and free_gb() - self.est / 1024 >= self.FLOOR_GB):
                self.path = COORD / ("%s-%d-%d.lock" % (self.task, os.getpid(), int(time.time() * 1000) % 100000))
                self.path.write_text(json.dumps({"pid": os.getpid(), "task": self.task, "est_mb": self.est,
                                                 "started": time.strftime("%Y-%m-%dT%H:%M:%S")}), encoding="utf-8")
                return self
            if waited % 120 == 0:
                print("  [lock] waiting: %d jobs running, %.1f GB free" % (n, free_gb()), flush=True)
            time.sleep(10)
            waited += 10

    def __exit__(self, *a):
        Path(self.path).unlink(missing_ok=True)


def cached_ok(p):
    """A cached render is reusable only if it's a real, non-trivial video (crashes can leave stubs)."""
    if not p.exists():
        return False
    if p.stat().st_size < 20000:
        p.unlink()
        return False
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_type",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    if "video" not in r.stdout:
        p.unlink()
        return False
    return True


# ---------------------------------------------------------------- video sources
def grade_vf(g, denoise):
    f = []
    if g:
        f.append("eq=brightness=%g:contrast=%g:saturation=%g:gamma=%g" % (
            g.get("b", 0), g.get("c", 1), g.get("s", 1), g.get("g", 1)))
        w = g.get("warm", 0)
        if w:
            f.append("colorbalance=rm=%g:bm=%g:rs=%g:bs=%g" % (w, -w, w / 2, -w / 2))
    if denoise:
        f.append("hqdn3d=4:3:6:4.5")
    return f


def crop_vf(crop, sw=3840, sh_=2160):
    if not crop:
        return []
    z, cx, cy = crop
    z = max(1.0, z)
    w, h = int(sw / z) // 2 * 2, int(sh_ / z) // 2 * 2
    x = int(min(max(cx * sw - w / 2, 0), sw - w))
    y = int(min(max(cy * sh_ - h / 2, 0), sh_ - h))
    return ["crop=%d:%d:%d:%d" % (w, h, x, y)]


def prep_shot(s):
    """Render one shot to an MP4 exactly (out-in)/speed long (+pad for crossfades).
    Returns (path, out_w, out_h, has_audio)."""
    clip, a, b = s["clip"], s["in"], s["out"]
    speed = s.get("speed", 1.0)
    over = s.get("pushin") is not None
    ow, oh = (int(W * OVER) // 2 * 2, int(H * OVER) // 2 * 2) if over else (W, H)
    dji = clip.startswith("dji_fly")                   # drone export (30 fps)
    pad = s.get("_pad", 0.0)                           # extra source tail for an outgoing crossfade
    k = key("f1", clip, a, b, speed, s.get("crop"), s.get("phone_y"), s.get("stab"), s.get("grade"), s.get("denoise"), over, pad, s.get("vf_pre"),
            s.get("vf_post"))
    out = SRC / "shots" / ("%s_%s.mp4" % (Path(clip).stem, k))
    if cached_ok(out):
        return out, ow, oh, speed >= 0.99 and not dji
    out.parent.mkdir(parents=True, exist_ok=True)
    src = raw_clip(clip)
    sa, sb = max(0.0, a), b + pad * speed
    dur = sb - sa
    vf = list(s.get("vf_pre") or [])                  # e.g. deflicker on a pumping exposure
    tmp = SRC / "tmp" / k
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    if s.get("stab"):
        trf = "stab.trf"
        ff("-ss", "%.3f" % sa, "-t", "%.3f" % dur, "-i", str(src),
           "-vf", "vidstabdetect=shakiness=6:accuracy=12:result=%s" % trf, "-f", "null", "-", cwd=tmp)
        st = s["stab"]          # True = standard (smoothing 18); a number > 1 = that smoothing window (long, to iron out handheld reframes)
        sm = int(st) if (not isinstance(st, bool) and isinstance(st, (int, float)) and st > 1) else 18
        vf.append("vidstabtransform=input=%s:smoothing=%d:zoom=4:interpol=bicubic" % (trf, sm))
    vf += phone_vf(s) if is_phone(clip) else crop_vf(s.get("crop"))
    vf.append("scale=%d:%d:flags=lanczos" % (ow, oh))
    vf += grade_vf(s.get("grade"), s.get("denoise"))
    if speed < 0.99:
        if dji:
            raise ValueError("no slow motion on drone clips (30 fps): %s" % clip)
        vf.append("setpts=PTS/%g" % speed)             # conform: the 59.94 fps camera frames played at half speed
    vf.append("fps=%d" % FPS)
    vf.append("format=yuv420p")
    vf += list(s.get("vf_post") or [])                 # 8-bit filters (deflicker outputs black on the camera's 10-bit video)
    if True:
        has_audio = speed >= 0.99 and not dji
        cmd = ["-threads", "4", "-ss", "%.3f" % sa, "-t", "%.3f" % dur, "-i", str(src), "-map", "0:v:0"]   # decode threads capped (shared machine)
        if has_audio:
            cmd += ["-map", "0:a:0?", "-c:a", "aac", "-b:a", "320k"]
        with Lock("shot-" + Path(clip).stem[-12:], 900):
            ff(*cmd, "-vf", ",".join(vf), "-c:v", "libx264", "-threads", "4", "-preset", "medium", "-crf", "15",
               "-t", "%.3f" % (dur / speed), str(out), cwd=tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    return out, ow, oh, has_audio


def prep_photo(s):
    raise ValueError("no still photos in this film")


def prep_audio(it):
    """16-bit 48 kHz WAV of [in, out] of the source, optionally denoised. Returns (path, gain_db)."""
    src = audio_src(it["src"])
    a, b = it["in"], it["out"]
    k = key("a2", it["src"], a, b, it.get("denoise")) if not it.get("af") else \
        key("a2", it["src"], a, b, it.get("denoise"), it["af"])
    out = SRC / "audio" / ("%s_%s.wav" % (it["src"].split(":", 1)[1].replace(" ", "_"), k))
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        af = ["afftdn=nf=-25"] if it.get("denoise") else []
        if it.get("af"):                               # optional extra chain, e.g. "volume=8dB,alimiter=..."
            af.append(it["af"])
        ff("-ss", "%.3f" % a, "-to", "%.3f" % b, "-i", str(src), "-vn", "-ac", "2", "-ar", "48000",
           *(["-af", ",".join(af)] if af else []), "-c:a", "pcm_s16le", str(out))
    g = it.get("gain_db", 0.0)
    if it.get("norm") is not None:
        L = lufs(out)
        if L is not None:
            g += it["norm"] - L
    return out, g


# ---------------------------------------------------------------- build
def layout(shots):
    """Chapter-clock start of each shot (crossfades overlap the previous shot)."""
    t, starts = 0.0, []
    for s in shots:
        d = s["dur"] if "photo" in s else (s["out"] - s["in"]) / s.get("speed", 1.0)
        x = s.get("xfade", 0.0)
        t = max(0.0, t - x)
        starts.append((t, d))
        t += d
    return starts, t


def env_js(points):
    """Piecewise-linear gain (linear units) through [(t, lin), ...] on the layer clock."""
    pts = ",".join("[%.3f,%.5f]" % p for p in points)
    return ("var t=input.time.seconds; var p=[%s];" % pts +
            "if(t<=p[0][0]) return p[0][1];"
            "for(var i=0;i<p.length-1;i++){ if(t<p[i+1][0]){ var a=p[i],b=p[i+1];"
            " return a[1]+(b[1]-a[1])*(t-a[0])/Math.max(1e-6,b[0]-a[0]); } }"
            "return p[p.length-1][1];")


def build(cut, review_only=False):
    cid = cut["id"]
    CHAP.mkdir(exist_ok=True)
    EXPORTS.mkdir(exist_ok=True)
    proj = CHAP / (cid + ".tsrct")
    mp4 = EXPORTS / (cut["out"] + ".mp4")
    shots = cut["shots"]
    for i, s in enumerate(shots[:-1]):                   # outgoing shots need a little tail under a crossfade
        s["_pad"] = shots[i + 1].get("xfade", 0.0)
    starts, total = layout(shots)
    # house rules: no still photos unless the cut list allows them; slow motion only on B-roll, sparingly
    photos = [i for i, s in enumerate(shots) if "photo" in s]
    if photos and not cut.get("allow_photos"):
        sys.exit("REFUSED: still photos are not allowed in the film (shots %s). Use video footage instead." % photos)
    slow = [s for s in shots if "clip" in s and s.get("speed", 1.0) < 0.79]
    slow_t = sum((s["out"] - s["in"]) / s["speed"] for s in slow)
    if total and slow_t / total > 0.15:
        print("WARNING: %.0f%% of this chapter is slow motion (%d shots). Keep it to occasional B-roll." % (100 * slow_t / total, len(slow)))
    if not review_only:
        prepped = []
        for i, s in enumerate(shots):
            print("  shot %02d %s" % (i, s.get("clip") or "P%s" % s.get("photo")), flush=True)
            prepped.append(prep_photo(s) if "photo" in s else prep_shot(s))
        auds = []
        for it in cut.get("audio", []):
            auds.append(prep_audio(it))

        with Lock("build-" + cid, 1400):
            if proj.exists():
                proj.unlink()
            os.chdir(CHAP)
            tsrct("project", "create", "--project", proj.name)
            for f in FONTS.glob("*.ttf"):
                tsrct("project", "import-font", "--project", proj.name, "--file", str(f))
            vids, acts = [], []
            for i, (s, (path, ow, oh, has_a), (t0, d)) in enumerate(zip(shots, prepped, starts)):
                aid = "v%03d" % i
                meta = json.loads(tsrct("project", "import-video", "--project", proj.name, "--file", str(path), "--asset-id", aid))
                lid = 1000 + i
                vol = 0.0                                  # all sound comes from the film stem (cut["mix"])
                over = ow != W
                tr = ({"anchorPoint": [ow / 2, oh / 2], "position": [W / 2, H / 2], "scale": [100 / OVER, 100 / OVER]}
                      if over else {"anchorPoint": [0, 0], "position": [0, 0], "scale": [100, 100]})
                tr.update(rotation=0, opacity=100)
                vids.append({"type": "Video", "id": lid, "name": "%02d %s" % (i, s.get("note", ""))[:80],
                             "activeRange": {"start": ms(t0), "duration": ms(d)},
                             "sourceRange": {"start": 0, "duration": ms(d)},
                             "sourceIntrinsicDuration": meta["durationMs"], "volume": round(min(vol, 4.0), 4),
                             "transform": tr, "source": {"assetId": aid, "fit": "cover"}})
                if s.get("xfade"):
                    x = s["xfade"]
                    acts.append({"type": "setFxPropertyKeyframes", "compositionId": "main",
                                 "property": {"layerId": lid, "propertyType": "opacity"},
                                 "keyframes": [{"id": "x%d-0" % i, "layerTime": 0, "value": {"type": "float", "value": 0}, "easing": {"type": "linear"}},
                                               {"id": "x%d-1" % i, "layerTime": ms(x), "value": {"type": "float", "value": 100}, "easing": {"type": "linear"}}]})
                if over:
                    s0, s1 = 100 / OVER, 100 / OVER * s["pushin"]
                    for ax in ("scaleX", "scaleY"):
                        acts.append({"type": "setFxPropertyKeyframes", "compositionId": "main",
                                     "property": {"layerId": lid, "propertyType": ax},
                                     "keyframes": [{"id": "p%d%s0" % (i, ax), "layerTime": 0, "value": {"type": "float", "value": s0}, "easing": {"type": "linear"}},
                                                   {"id": "p%d%s1" % (i, ax), "layerTime": ms(d), "value": {"type": "float", "value": s1}, "easing": {"type": "linear"}}]})
            alay = []
            items = []   # (index, item, path, gain_db, t0, dur, envelope points on the item clock)
            for j, (it, (path, g)) in enumerate(zip(cut.get("audio", []), auds)):
                t0 = it["t"] if "t" in it else starts[it["shot"]][0] + it.get("offset", 0.0)
                d = min(it["out"] - it["in"], total - t0)
                fi, fo = (it.get("fade") or [0.05, 0.05])
                base = db2lin(g)
                pts = [(0, 0.0), (max(fi, 0.02), base)]
                for (w0, w1, ddb) in it.get("duck", []):
                    a0, a1 = w0 - t0, w1 - t0
                    if a1 <= 0 or a0 >= d:
                        continue
                    lo = db2lin(g + ddb)
                    pts += [(max(a0 - 0.4, 0.03), base), (max(a0, 0.04), lo), (min(a1, d - 0.05), lo), (min(a1 + 0.4, d - 0.04), base)]
                pts += [(max(d - max(fo, 0.02), 0.05), base), (d, 0.0)]
                pts = sorted({round(p[0], 3): p for p in pts}.values())
                items.append((j, it, path, g, t0, d, pts))
            if cut.get("mix"):
                stem = Path(cut["mix"])
                tsrct("project", "import-asset", "--project", proj.name, "--file", str(stem), "--asset-id", "mix", "--kind", "audio")
                alay.append({"id": 3000, "name": "Film audio stem (slice)", "type": "Audio",
                             "activeRange": {"start": 0, "duration": ms(total)}, "sourceRange": {"start": 0, "duration": ms(total)},
                             "sourceIntrinsicDuration": ms(total), "source": {"assetId": "mix"}, "volume": 1.0, "captionsEnabled": False})
            elif cut.get("premix_audio", True) and items:
                # one pre-mixed stem instead of N imports (each import rewrites the whole project file)
                stem = premix(cid, items, total)
                tsrct("project", "import-asset", "--project", proj.name, "--file", str(stem), "--asset-id", "mix", "--kind", "audio")
                alay.append({"id": 3000, "name": "Audio mix (%d items, see cut list)" % len(items), "type": "Audio",
                             "activeRange": {"start": 0, "duration": ms(total)}, "sourceRange": {"start": 0, "duration": ms(total)},
                             "sourceIntrinsicDuration": ms(total), "source": {"assetId": "mix"}, "volume": 1.0, "captionsEnabled": False})
            else:
                for (j, it, path, g, t0, d, pts) in items:
                    aid = "a%03d" % j
                    tsrct("project", "import-asset", "--project", proj.name, "--file", str(path), "--asset-id", aid, "--kind", "audio")
                    lid = 3000 + j
                    alay.append({"id": lid, "name": "A%02d %s" % (j, it["src"]), "type": "Audio",
                                 "activeRange": {"start": ms(t0), "duration": ms(d)},
                                 "sourceRange": {"start": 0, "duration": ms(d)},
                                 "sourceIntrinsicDuration": ms(it["out"] - it["in"]), "source": {"assetId": aid},
                                 "volume": round(db2lin(g), 5), "captionsEnabled": False})
                    acts.append({"type": "setFxPropertyAnimator", "compositionId": "main",
                                 "property": {"layerId": lid, "propertyType": "volume"},
                                 "animator": {"type": "jsScript", "layerTimeJsCode": env_js(pts)}, "dependencies": []})
            fronts, n = cards(cut, total, acts)
            tsrct("project", "checkout", "--project", proj.name, "--output", str(WORK / ("%s.editable.json" % cid)))
            doc = json.loads((WORK / ("%s.editable.json" % cid)).read_text(encoding="utf-8"))
            doc["dimensions"] = {"width": W, "height": H}
            doc["duration"] = round(total, 3)
            doc["composition"]["layers"] = vids[::-1] + alay
            (WORK / ("%s.editable.json" % cid)).write_text(json.dumps(doc), encoding="utf-8")
            tsrct("project", "commit", "--project", proj.name, "--file", str(WORK / ("%s.editable.json" % cid)))
            acts = fronts + acts
            (WORK / ("%s.actions.json" % cid)).write_text(json.dumps(acts), encoding="utf-8")
            if acts:
                tsrct("project", "apply", "--project", proj.name, "--actions", str(WORK / ("%s.actions.json" % cid)))
        print("  exporting %.1f s ..." % total, flush=True)
        with Lock("export-" + cid, 1600):
            os.chdir(CHAP)
            tsrct("export", "--project", proj.name, "--output", str(mp4))
    write_srt(cut, EXPORTS / (cut["out"] + ".srt"))
    review(cut, starts, total, proj, mp4)


def env_expr(pts):
    """ffmpeg volume expression (eval=frame) for piecewise-linear gain through [(t, lin), ...]."""
    e = "%.6f" % pts[-1][1]
    for (t0, v0), (t1, v1) in reversed(list(zip(pts, pts[1:]))):
        seg = "%.6f+(%.6f)*(t-%.3f)/%.4f" % (v0, v1 - v0, t0, max(1e-4, t1 - t0))
        e = "if(lt(t,%.3f),%s,%s)" % (t1, seg, e)
    return "if(lt(t,%.3f),%.6f,%s)" % (pts[0][0], pts[0][1], e)


def premix(cid, items, total):
    """Mix audio items (envelopes, placement) into one 48 kHz stereo WAV the length of the chapter."""
    k = key("mix2", cid, round(total, 3), [(str(p), round(t0, 3), round(d, 3), pts) for (_, _, p, _, t0, d, pts) in items])
    out = SRC / "audio" / ("%s_mix_%s.wav" % (cid, k))
    if out.exists():
        return out
    tmp = SRC / "tmp" / ("mix_" + k)
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    parts = []
    for n in range(0, len(items), 24):          # chunks keep command lines and filter graphs small
        chunk = items[n:n + 24]
        fl, ins = [], []
        for i, (_, _, path, _, t0, d, pts) in enumerate(chunk):
            ins += ["-i", str(path)]
            fl.append("[%d:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:%.4f,asetpts=PTS-STARTPTS,"
                      "volume=eval=frame:volume='%s',adelay=%d:all=1[a%d]" % (i, d, env_expr(pts), int(round(t0 * 1000)), i))
        fl.append("%samix=inputs=%d:normalize=0:dropout_transition=0,apad,atrim=0:%.4f[m]" % (
            "".join("[a%d]" % i for i in range(len(chunk))), len(chunk), total))
        (tmp / ("f%d.txt" % n)).write_text(";".join(fl), encoding="utf-8")
        part = tmp / ("p%03d.wav" % n)
        ff(*ins, "-/filter_complex", str(tmp / ("f%d.txt" % n)), "-map", "[m]", "-c:a", "pcm_f32le", str(part))
        parts.append(part)
    ins = sum([["-i", str(p)] for p in parts], [])
    ff(*ins, "-filter_complex", "%samix=inputs=%d:normalize=0:dropout_transition=0[m]" % (
        "".join("[%d:a]" % i for i in range(len(parts))), len(parts)) if len(parts) > 1 else "[0:a]anull[m]",
       "-map", "[m]", "-c:a", "pcm_s24le", "-ar", "48000", str(out))
    shutil.rmtree(tmp, ignore_errors=True)
    return out


def cards(cut, total, acts):
    """Chapter fades + text cards as front layers (created via actions)."""
    fr = []
    ident = {"anchorPoint": [0, 0], "position": [0, 0], "scale": [100, 100], "rotation": 0, "opacity": 100}
    lid = 5000

    def rect(t, d, rgba, name, keys):
        nonlocal lid
        lid += 1
        fr.append({"type": "createFxRectLayer", "compositionId": "main", "layerId": lid, "name": name, "insertIndex": 0,
                   "activeRange": {"start": ms(t), "duration": ms(d)}, "transform": dict(ident),
                   "rect": {"size": [W, H], "fillColor": rgba}})
        acts.append(fade(lid, keys))

    def text(t, d, s, font, size, pos, box, rgba=(1, 1, 1, 1), just="center", name="text"):
        nonlocal lid
        lid += 1
        fr.append({"type": "createFxTextLayer", "compositionId": "main", "layerId": lid, "name": name, "insertIndex": 0,
                   "activeRange": {"start": ms(t), "duration": ms(d)}, "transform": dict(ident, position=list(pos)),
                   "sourceText": {"text": s, "fontFamily": font[0], "fontStyle": font[1], "fontSize": size,
                                  "fillColor": list(rgba), "justification": just, "boxText": True,
                                  "boxPosition": [0, 0], "boxSize": list(box)}})
        acts.append(fade(lid, [(0, 0), (0.6, 100), (d - 0.6, 100), (d, 0)]))
        return lid

    fi, fo = cut.get("fade_in", 0.6), cut.get("fade_out", 0.8)
    if fi:
        rect(0, fi + 0.05, [0, 0, 0, 1], "fade in", [(0, 100), (fi, 0)])
    if fo:
        rect(total - fo, fo, [0, 0, 0, 1], "fade out", [(0, 0), (fo, 100)])
    for c in cut.get("cards", []):
        t, d, st = c["t"], c["d"], c["style"]
        if st == "chapter":
            rect(t, d, [0, 0, 0, 0.28], "card scrim", [(0, 0), (0.6, 100), (d - 0.6, 100), (d, 0)])
            text(t, d, c["text"], SERIF, 104, (0, 450), (W, 170), name="chapter card")
        elif st == "title":
            rect(t, d, [0, 0, 0, 0.32], "title scrim", [(0, 0), (0.8, 100), (d - 0.8, 100), (d, 0)])
            text(t, d, c["text"], SERIF, 132, (0, 385), (W, 200), name="title names")
            if c.get("sub"):
                text(t, d, c["sub"], SANS, 34, (0, 590), (W, 120), (1, 1, 1, 0.92), name="title sub")
        elif st == "lower":
            text(t, d, c["text"], SERIF, 72, (110, 820), (1400, 110), just="left", name="lower name")
            if c.get("sub"):
                text(t, d, c["sub"], SANS, 36, (114, 925), (1400, 70), (1, 1, 1, 0.92), just="left", name="lower role")
        elif st == "caption":
            text(t, d, c["text"], SANS, 32, (110, 950), (1400, 60), (1, 1, 1, 0.92), just="left", name="caption")
        elif st == "credits":
            rect(t, d, [0, 0, 0, 0.35], "credits scrim", [(0, 0), (0.6, 100), (d - 0.6, 100), (d, 0)])
            if c.get("head"):
                text(t, d, c["head"], SERIF, 84, (0, 330), (W, 140), name="credits head")
            text(t, d, c["text"], SANS, 36, (0, 480 if c.get("head") else 380), (W, 420), (1, 1, 1, 0.95), name="credits body")
    return fr, lid


def fade(lid, keys):
    return {"type": "setFxPropertyKeyframes", "compositionId": "main",
            "property": {"layerId": lid, "propertyType": "opacity"},
            "keyframes": [{"id": "f%d-%d" % (lid, i), "layerTime": ms(t), "value": {"type": "float", "value": v},
                           "easing": {"type": "cubicBezier", "x1": 0.25, "y1": 0, "x2": 0.25, "y2": 1}}
                          for i, (t, v) in enumerate(keys)]}


def srt_ts(t):
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return "%02d:%02d:%06.3f" % (h, m, s)


def write_srt(cut, path):
    subs = sorted(cut.get("subs", []), key=lambda x: x["t"])
    if not subs:
        path.unlink(missing_ok=True)
        return
    with open(path, "w", encoding="utf-8") as f:
        for i, s in enumerate(subs, 1):
            f.write("%d\n%s --> %s\n%s\n\n" % (i, srt_ts(s["t"]).replace(".", ","),
                                               srt_ts(s["t"] + s["d"]).replace(".", ","), s["text"].strip()))


# ---------------------------------------------------------------- review
def review(cut, starts, total, proj, mp4):
    """Filmstrip of every shot (start+mid), loudness, and a report for the reviewer."""
    CHECKS.mkdir(exist_ok=True)
    cid = cut["id"]
    rep = {"id": cid, "duration": round(total, 2), "mp4": str(mp4)}
    if mp4.exists():
        rep["probe"] = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
                           "-of", "compact", str(mp4)]).strip().splitlines()
        rep["lufs"] = lufs(mp4)
        rep["true_peak_dbtp"] = true_peak(mp4)
    ts = []
    for (t0, d) in starts:
        ts += [ms(t0 + min(0.25, d / 4)), ms(t0 + d / 2)]
    ts = [min(t, ms(total) - 40) for t in ts]
    strips = []
    for n in range(0, len(ts), 20):
        out = CHECKS / ("%s_strip_%02d.png" % (cid, n // 20))
        try:
            os.chdir(CHAP)
            tsrct("filmstrip", "--project", proj.name, "--timestamps-ms", ",".join(map(str, ts[n:n + 20])),
                  "--tile-width", "384", "--tile-height", "216", "--output", str(out))
            strips.append(str(out))
        except Exception as e:
            strips.append("FAILED: %s" % str(e)[:200])
    rep["strips"] = strips
    (CHECKS / ("%s_report.json" % cid)).write_text(json.dumps(rep, indent=1), encoding="utf-8")
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    cut = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    build(cut, review_only="--review-only" in sys.argv)
