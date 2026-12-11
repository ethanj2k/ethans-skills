"""Camera-motion timeline for a clip range (checks that moves settle before a cut).

usage: python motion_timeline.py CLIP START END            (prints the timeline + summary)
       python motion_timeline.py CLIP START END --json     (summary only, as JSON)
CLIP = file name or short id (see strip.py). Decodes a 320 px grey proxy at 10 fps, measures the global shift between frames
(phase correlation), smooths it over ~1 s and reports, every 0.25 s, the CAMERA motion in % of frame width per second:
  pan-R/pan-L (camera turning right/left), tilt-U/tilt-D, static (< 3 %/s), plus 'shake' (unsmoothed residual).
Summary: dir_in (first 0.5 s), dir_out (last 0.5 s), peak speed, settled_from (the time after which the smoothed speed
stays < 20 % of the range's peak, i.e. the move has landed) and whether the range ends mid-move.
Rules this supports: out-points come after the settle; moving->moving cuts must match direction within 45 deg.
"""
import json, math, os, subprocess, sys
from pathlib import Path
import numpy as np
import cv2

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strip import resolve
from lowprio import low_priority

W, H, FPS = 320, 180, 10


def frames(src, a, b):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-threads", "4", "-ss", "%.3f" % a, "-t", "%.3f" % (b - a),
                          "-i", str(src), "-vf", "fps=%d,scale=%d:%d,format=gray" % (FPS, W, H), "-f", "rawvideo", "-"],
                         capture_output=True, **low_priority(idle=True)).stdout
    n = len(raw) // (W * H)
    return np.frombuffer(raw[:n * W * H], np.uint8).reshape(n, H, W).astype(np.float32)


def analyse(clip, a, b):
    src = resolve(clip)
    f = frames(src, a, b)
    win = cv2.createHanningWindow((W, H), cv2.CV_32F)
    v = []
    for i in range(1, len(f)):
        (dx, dy), resp = cv2.phaseCorrelate(f[i - 1], f[i], win)
        if resp < 0.03:                      # no reliable match (blur, big change): treat as unknown
            dx, dy = (v[-1] if v else (0.0, 0.0))
        v.append((-dx, -dy))                 # camera motion is opposite to the image shift
    v = np.array(v) if v else np.zeros((0, 2))
    # % of frame width per second
    sp = v * FPS / W * 100
    k = max(1, FPS)                          # ~1 s smoothing
    ker = np.ones(k) / k
    sm = np.column_stack([np.convolve(sp[:, j], ker, "same") for j in (0, 1)]) if len(sp) else sp
    mag = np.hypot(sm[:, 0], sm[:, 1]) if len(sm) else np.zeros(0)
    shake = np.hypot(*(sp - sm).T) if len(sp) else np.zeros(0)
    t = a + (np.arange(len(sm)) + 1) / FPS

    def label(vx, vy):
        if math.hypot(vx, vy) < 3:
            return "static"
        if abs(vx) >= abs(vy):
            return "pan-R" if vx > 0 else "pan-L"
        return "tilt-D" if vy > 0 else "tilt-U"

    def avg(sel):
        if not sel.any():
            return [0.0, 0.0]
        return [float(sm[sel, 0].mean()), float(sm[sel, 1].mean())]

    peak = float(mag.max()) if len(mag) else 0.0
    thr = max(0.2 * peak, 3.0)
    moving = np.where(mag >= thr)[0]
    settled_from = float(t[moving[-1]] + 1 / FPS) if len(moving) else a
    din, dout = avg(t <= a + 0.5), avg(t >= b - 0.5)
    summ = {"clip": src.name, "in": a, "out": b, "peak_speed": round(peak, 1),
            "dir_in": label(*din), "vec_in": [round(x, 1) for x in din],
            "dir_out": label(*dout), "vec_out": [round(x, 1) for x in dout],
            "settled_from": round(settled_from, 2), "ends_mid_move": bool(math.hypot(*dout) >= thr),
            "shake_rms": round(float(np.sqrt((shake ** 2).mean())) if len(shake) else 0.0, 2)}
    rows = [(round(float(t[i]), 2), round(float(sm[i, 0]), 1), round(float(sm[i, 1]), 1), label(*sm[i]), round(float(shake[i]), 1))
            for i in range(len(t))]
    return summ, rows


def main():
    clip, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    summ, rows = analyse(clip, a, b)
    if "--json" in sys.argv:
        print(json.dumps(summ))
        return
    for r in rows[::max(1, FPS // 4)]:
        print("  %7.2f  vx %+6.1f  vy %+6.1f  %-7s shake %.1f" % r)
    print(json.dumps(summ))


if __name__ == "__main__":
    main()
