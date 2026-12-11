# Efficient frame sampling for video OCR, and deduplicating repeated OCR results

- **Sources:**
  - FFmpeg filters docs (select, scdet, mpdecimate, fps, showinfo): https://ffmpeg.org/ffmpeg-filters.html
  - videocr's similarity-merge approach (`sim_threshold`, Levenshtein ratio): https://github.com/apm1467/videocr
  - Frame-rate advice for overlays (1 Hz is enough for clock overlays): https://www.technetexperts.com/tesseract-ocr-video-accuracy/
  - video-subtitle-extractor (keyframe extraction + duplicate removal): https://github.com/YaoFANGUK/video-subtitle-extractor
- **Type:** Synthesis with original example code
- **Why it matters:** OCR costs roughly 0.1-1 s per frame on CPU, and video text persists for seconds. OCR'ing every frame wastes 25-60x the compute and produces piles of near-identical strings. Sample smartly, skip unchanged frames, then merge repeats into time ranges.

## Sampling strategies (cheapest first)
| Strategy | Command | Good for |
|---|---|---|
| Fixed low rate | `ffmpeg -i in.mp4 -vf fps=1 f/%06d.png` (or `fps=1/2`) | Date-stamps, scoreboards, anything updating at 1 Hz or slower |
| Keyframes only | `ffmpeg -skip_frame nokey -i in.mp4 -vf "select='eq(pict_type\,I)',showinfo" -fps_mode vfr k/%05d.png` | Fast first-pass catalogue. The encoder already places I-frames at big changes |
| Scene change | `-vf "select='gt(scene\,0.3)',showinfo" -fps_mode vfr` | Slides, signs entering frame, title cards |
| Drop near-duplicates | `-vf "fps=2,mpdecimate=hi=768:lo=320:frac=0.33,showinfo" -fps_mode vfr` | Mostly static shots where text appears occasionally |
| ROI-only change detection | Crop the subtitle or stamp region, diff consecutive crops, OCR only when the diff exceeds a threshold | Subtitles and lower-thirds |
| Per-shot representative | 1-3 sharpest frames per PySceneDetect shot | Cataloguing (what text appears in this shot?) |

Parse `showinfo`'s `pts_time:` from stderr to keep the timestamp of every extracted frame. Do OCR on the cropped, preprocessed ROI, not the whole frame, when you can.

## ROI change gate (skip OCR when the text area is unchanged)
```python
import cv2, numpy as np
prev = None
def roi_changed(roi_gray, thresh=6.0):
    global prev
    small = cv2.resize(roi_gray, (160, 40))
    changed = prev is None or float(np.mean(cv2.absdiff(small, prev))) > thresh
    prev = small
    return changed
```

## Merging repeated OCR results into time ranges
Tesseract output for the same on-screen text flickers between frames ("PIER 39", "PIER 3S", "PlER 39"). videocr merges lines whose **Levenshtein ratio is above 90** (`sim_threshold=90`) and drops words under **confidence 65** (`conf_threshold=65`). The same idea, standalone:
```python
from rapidfuzz import fuzz          # pip install rapidfuzz
def merge_runs(samples, sim=88, max_gap=1.5):
    """samples: list of (t_seconds, text, mean_conf) in time order."""
    runs = []
    for t, text, conf in samples:
        text = " ".join(text.split())
        if not text:
            continue
        if runs and t - runs[-1]["end"] <= max_gap and fuzz.ratio(text, runs[-1]["best"]) >= sim:
            r = runs[-1]; r["end"] = t; r["votes"].append((text, conf))
            if conf > r["best_conf"]:
                r["best"], r["best_conf"] = text, conf      # keep highest-confidence reading
        else:
            runs.append(dict(start=t, end=t, best=text, best_conf=conf, votes=[(text, conf)]))
    return runs   # -> [{"start","end","best",...}] = one row per on-screen text event
```
- Pick the final string by **majority vote** across the run, falling back to the highest-confidence reading. Votes fix single-frame misreads.
- Extend each run's `end` by one sampling interval when writing SRT or index rows.
- Normalise before comparing: case-fold, strip punctuation, collapse whitespace.

## Budget rule of thumb
For cataloguing (not subtitle extraction): 1-3 frames per shot plus scene-change frames is usually under 5% of 1 fps sampling. Run full 1-2 fps ROI OCR only on sources you know carry overlays (camcorder tapes, screen recordings, sports).
