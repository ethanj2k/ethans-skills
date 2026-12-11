"""Verify a finished 4K film and copy it (+ its .srt) to the delivery folder.

usage: python deliver4k.py [--copy | --copy-only] [--suffix=" (4K)"] [--deliver DIR]
  Run it from the version folder (<project>/.work/<version>/, beside project.json). The film is project.json "out"
  (default exports/final/<film> (4K).mp4); the delivery folder is --deliver or project.json "deliver".
Checks: ffprobe stream durations (video and audio both full length) and frame count vs cuts/film.json; loudness
(ebur128); one decode at thumbnail size that flags single-frame flashes and black frames (outside the opening and
closing fades) and writes cut-pair contact sheets (checks/cuts_N.png) to eyeball; then copy with no overwrite and
SHA-256 compare. Never deletes anything.
"""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import project
from lowprio import low_priority


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def main():
    P, W, film = project.ROOT, project.WORK, project.FILM
    suffix = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--suffix=")), None)   # e.g. --suffix= for "My Trip 2025.mp4"
    mp4 = project.OUT if suffix is None else P / "exports" / "final" / (film + suffix + ".mp4")
    srt_src = P / "exports" / (film + ".srt")
    srt = mp4.with_suffix(".srt")
    FILMS = Path(sys.argv[sys.argv.index("--deliver") + 1]) if "--deliver" in sys.argv else project.DELIVER
    if FILMS is None and ("--copy" in sys.argv or "--copy-only" in sys.argv):
        sys.exit("no delivery folder: pass --deliver DIR or set project.json \"deliver\"")
    c = json.load(open(W / "cuts" / "film.json", encoding="utf-8"))
    if "--copy-only" in sys.argv:          # after the scan was reviewed: copy + verify only
        shutil.copyfile(srt_src, srt)
        out = {}
        for f in (mp4, srt):
            dst = FILMS / f.name
            if dst.exists():
                raise SystemExit("refusing to overwrite %s" % dst)
            shutil.copyfile(f, dst)
            out[f.name] = (sha(f) == sha(dst), dst.stat().st_size)
        print(json.dumps(out, indent=1))
        return
    want = round(c["total"] * 30)
    rep = {"film": str(mp4)}
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,duration,nb_frames",
                                   "-of", "json", str(mp4)], capture_output=True, text=True).stdout)
    rep["streams"] = j["streams"]
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(mp4), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    rep["loudness"] = [l.strip() for l in r.splitlines() if l.strip().startswith(("I:", "Peak:"))][-2:]
    cuts = [round(s["g_at"] * 30) for s in c["shots"][1:]]
    wantf = set()
    for f in cuts:
        wantf.update((f - 1, f))
    w, h = 240, 135
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-threads", "4", "-i", str(mp4), "-vf", "scale=%d:%d" % (w, h),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, **low_priority())
    n, keep, L = 0, {}, []
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3:
            break
        a = np.frombuffer(b, np.uint8).reshape(h, w, 3)
        L.append(a.mean())
        if n in wantf:
            keep[n] = a.copy()
        n += 1
    L = np.array(L)
    rep["frames"] = n
    rep["frames_expected"] = want
    rep["flashes"] = [i for i in range(1, len(L) - 1) if abs(L[i] - L[i - 1]) > 25 and abs(L[i] - L[i + 1]) > 25 and abs(L[i - 1] - L[i + 1]) < 12]
    rep["black_frames"] = [i for i in range(30, len(L) - 120) if L[i] < 6][:20]
    fr = sorted(keep)
    tiles = [np.hstack([keep[fr[k]], np.full((h, 4, 3), 255, np.uint8), keep[fr[k + 1]]]) for k in range(0, len(fr) - 1, 2)]
    rows = [np.hstack(tiles[i:i + 6] + [np.zeros_like(tiles[0])] * max(0, 6 - len(tiles[i:i + 6]))) for i in range(0, len(tiles), 6)]
    sheets = []
    for k in range(0, len(rows), 12):
        out = W / "checks" / ("cuts_%d.png" % (k // 12))
        Image.fromarray(np.vstack(rows[k:k + 12])).save(out)
        sheets.append(str(out))
    rep["sheets"] = sheets
    ok = n == want and not rep["flashes"] and not rep["black_frames"] and all(
        abs(float(s.get("duration", 0)) - c["total"]) < 0.2 for s in j["streams"])
    rep["checks_ok"] = ok
    if ok and "--copy" in sys.argv:
        shutil.copyfile(srt_src, srt)
        for f in (mp4, srt):
            dst = FILMS / f.name
            if dst.exists():
                raise SystemExit("refusing to overwrite %s" % dst)
            shutil.copyfile(f, dst)
            rep["sha_" + f.suffix[1:]] = [sha(f), sha(dst)]
        rep["copied"] = all(v[0] == v[1] for k, v in rep.items() if k.startswith("sha_"))
    print(json.dumps(rep, indent=1, default=str))


if __name__ == "__main__":
    main()
