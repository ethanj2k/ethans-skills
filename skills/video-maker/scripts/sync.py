"""Find the time offset between two recordings of the same sound by cross-correlation.

usage: python sync.py A_SRC A_START A_END B_SRC B_GUESS [SEARCH=8]
  *_SRC: "clip:C0001.MP4", "memo:Voice memo 1" or "music:1_first_song" (same names as fvm.audio_src)
  A_START..A_END: a distinctive 10-30 s window in A (speech or music, not silence)
  B_GUESS: where you think A_START happens in B (e.g. from transcript word times)
Prints OFFSET = (B time) - (A time), i.e. b = a + OFFSET, plus a confidence score.
Works on 100 Hz loudness-onset envelopes, so different mics/rooms still line up.
"""
import subprocess
import numpy as np
import sys
from pathlib import Path
_here = Path(__file__).resolve().parent
sys.path[:0] = [str(_here), str(_here / "pipeline")]   # works beside the pipeline copy or from this skill's scripts/
import fvm as vm                                       # needs project.json beside fvm.py

SR = 8000


def env(src, a, b):
    path = vm.audio_src(src)
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", "%.3f" % max(0, a), "-to", "%.3f" % b,
                          "-i", str(path), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32)
    hop = SR // 100
    n = len(x) // hop
    e = np.log1p(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)))
    d = np.maximum(np.diff(e, prepend=e[:1]), 0)       # onsets
    return (d - d.mean()) / (d.std() + 1e-9)


def main():
    asrc, a0, a1, bsrc, guess = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], float(sys.argv[5])
    search = float(sys.argv[6]) if len(sys.argv) > 6 else 8.0
    ea = env(asrc, a0, a1)
    eb = env(bsrc, guess - search, guess + (a1 - a0) + search)
    best, lag = -1e9, 0
    scores = []
    for k in range(0, len(eb) - len(ea) + 1):
        c = float(np.dot(ea, eb[k:k + len(ea)])) / len(ea)
        scores.append(c)
        if c > best:
            best, lag = c, k
    sc = np.array(scores)
    second = np.sort(sc)[-50] if len(sc) > 60 else 0
    b_start = guess - search + lag / 100.0
    print("A %s @ %.2f  ->  B %s @ %.2f" % (asrc, a0, bsrc, b_start))
    print("OFFSET %.3f  (b = a + offset)   peak %.3f  next-best-ish %.3f  %s" % (
        b_start - a0, best, second, "CONFIDENT" if best > 0.3 and best > 1.5 * max(second, 0.05) else "CHECK"))


if __name__ == "__main__":
    main()
