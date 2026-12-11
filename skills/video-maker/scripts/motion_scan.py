"""Find camera "resets" inside shots: the operator pans/tilts one way, then swings back
(usually faster) to start the move again without stopping the recording. Also flags
shots that use the first 2 s / last 1 s of a source clip (camera settling after record).

usage: python motion_scan.py <chapter mp4> <cutlist.json>      (scan an export)
       python motion_scan.py --clip CLIP [START END]           (scan a raw source clip)

Global motion per frame is estimated with phase correlation on 192x108 greyscale frames.
A reset = a sustained move (>= 0.5 s, >= 12 px of travel at 192 px wide) followed within
1.5 s by a move in the opposite direction covering >= 50% of that travel. Edit points
(+-0.3 s) are ignored for exports.
"""
import json, subprocess
import numpy as np
import sys
from pathlib import Path
_here = Path(__file__).resolve().parent
sys.path[:0] = [str(_here), str(_here / "pipeline")]   # works beside the pipeline copy or from this skill's scripts/
import fvm as vm                                       # needs project.json beside fvm.py

W, H, FPS = 192, 108, 25.0


def frames(path, a=None, b=None):
    pre = (["-ss", "%.3f" % a] if a is not None else []) + (["-to", "%.3f" % b] if b is not None else [])
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", *pre, "-i", str(path), "-vf",
                          "fps=%g,scale=%d:%d,format=gray" % (FPS, W, H), "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    n = W * H
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n:
            break
        yield np.frombuffer(buf, np.uint8).astype(np.float32).reshape(H, W)


def motion(path, a=None, b=None):
    win = np.outer(np.hanning(H), np.hanning(W))
    prev, mv = None, []
    for f in frames(path, a, b):
        if prev is not None:
            A = np.fft.fft2((prev - prev.mean()) * win)
            B = np.fft.fft2((f - f.mean()) * win)
            R = A * np.conj(B)
            R /= np.abs(R) + 1e-6
            r = np.fft.ifft2(R).real
            y, x = np.unravel_index(np.argmax(r), r.shape)
            y = y - H if y > H // 2 else y
            x = x - W if x > W // 2 else x
            mv.append((x, y, float(r.max())))
        prev = f
    return np.array(mv, dtype=float).reshape(-1, 3)


def resets(mv, ignore=None):
    """Return [(t_start, t_reverse, t_end, axis, travel, back)] for pan-then-swing-back events."""
    out = []
    n = len(mv)
    if n < 10:
        return out
    ok = mv[:, 2] >= 0.06
    for ax, name in ((0, "pan"), (1, "tilt")):
        v = np.where(ok, mv[:, ax], 0.0)
        v = np.convolve(v, np.ones(5) / 5, mode="same")          # smooth 0.2 s
        sign = np.sign(np.where(np.abs(v) < 0.25, 0, v))
        runs, i = [], 0                                           # runs of consistent direction
        while i < n:
            j = i
            while j + 1 < n and sign[j + 1] == sign[i]:
                j += 1
            if sign[i] != 0:
                runs.append((i, j, sign[i], float(np.sum(v[i:j + 1]))))
            i = j + 1
        for k in range(len(runs) - 1):
            i0, j0, s0, d0 = runs[k]
            if (j0 - i0 + 1) / FPS < 0.5 or abs(d0) < 12:
                continue
            for i1, j1, s1, d1 in runs[k + 1:]:
                if (i1 - j0) / FPS > 1.5:
                    break
                if s1 == -s0 and abs(d1) >= 0.5 * abs(d0):
                    t = lambda x: (x + 1) / FPS
                    if ignore is not None and ignore[min(i1, n - 1)]:
                        break
                    out.append((t(i0), t(i1), t(j1), name, abs(d0), abs(d1)))
                    break
    return sorted(out)


def clip_edges(shots, starts):
    msgs, durs = [], {}
    for k, s in enumerate(shots):
        if "clip" not in s:
            continue
        c = s["clip"]
        if c not in durs:
            durs[c] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                            str(vm.raw_clip(c))], capture_output=True, text=True).stdout or 0)
        d = durs[c]
        if s["in"] < 2.0 or (d and s["out"] > d - 1.0):
            msgs.append("  CLIP-EDGE shot %d %s in %.2f out %.2f (clip %.1f s) at %.2f s" % (k, c, s["in"], s["out"], d, starts[k][0]))
    return msgs


def main():
    if sys.argv[1] == "--clip":
        c = sys.argv[2]
        a = float(sys.argv[3]) if len(sys.argv) > 3 else None
        b = float(sys.argv[4]) if len(sys.argv) > 4 else None
        ev = resets(motion(vm.raw_clip(c), a, b))
        off = a or 0.0
        print("%s: %d reset(s)" % (c, len(ev)))
        for t0, tr, t1, ax, d0, d1 in ev:
            print("  %s %.2f->%.2f back by %.2f  (%s %d px, back %d px)" % (c, t0 + off, tr + off, t1 + off, ax, d0, d1))
        return
    mp4, cl = sys.argv[1], sys.argv[2]
    shots = json.load(open(cl, encoding="utf-8"))["shots"]
    for i, s in enumerate(shots[:-1]):
        s["_pad"] = shots[i + 1].get("xfade", 0.0)
    starts, _ = vm.layout(shots)
    mv = motion(mp4)
    t = (np.arange(len(mv)) + 1) / FPS
    ignore = np.zeros(len(mv), bool)
    for c, _ in starts:
        ignore |= np.abs(t - c) < 0.3
    ev = resets(mv, ignore)
    print("%s: %d reset(s)" % (mp4, len(ev)))
    for t0, tr, t1, ax, d0, d1 in ev:
        k = max([i for i, (c, _) in enumerate(starts) if c <= tr], default=-1)
        s = shots[k] if k >= 0 else {}
        print("  RESET %6.2f-%6.2f s (swings back at %.2f)  shot %d %s  %s %d px, back %d px" % (
            t0, t1, tr, k, s.get("clip", "photo"), ax, d0, d1))
    for m in clip_edges(shots, starts):
        print(m)


if __name__ == "__main__":
    main()
