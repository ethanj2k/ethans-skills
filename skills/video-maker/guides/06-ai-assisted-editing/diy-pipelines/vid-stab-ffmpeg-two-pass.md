# vid.stab two-pass stabilisation in FFmpeg (and using its transforms as a shake score)

- **Author:** Georg Martius (vid.stab library, LGPL-2.1+); FFmpeg filter docs
- **Sources:** https://github.com/georgmartius/vid.stab ; https://ffmpeg.org/ffmpeg-filters.html (vidstabdetect / vidstabtransform). Defaults below were cross-checked with `ffmpeg -h filter=...` on ffmpeg 7.0.2.
- **Type:** Library README + official filter docs
- **Why it is well regarded:** It is the best free scriptable image-based stabiliser. It estimates translation and rotation, smooths the camera path (Gaussian, or an L1-optimal path after Grundmann et al.), zooms automatically to hide borders, and has a tripod mode. It ships in most static ffmpeg builds (`--enable-libvidstab`).

## Pass 1: vidstabdetect
| Option | Range | Default | Notes |
|---|---|---|---|
| `result` | path | transforms.trf | Output transforms file |
| `shakiness` | 1-10 | 5 | Raise to 8-10 for running or handheld action |
| `accuracy` | 1-15 | 15 | Keep at 15 (must be >= shakiness) |
| `stepsize` | 1-32 | 6 | Search step |
| `mincontrast` | 0-1 | 0.25 in ffmpeg 7 (README says 0.3) | Lower (0.1-0.2) for low-contrast scenes: snow, sea, night |
| `tripod` | frame # | 0 | Reference frame for virtual tripod |
| `show` | 0-2 | 0 | Draw fields and vectors for debugging |
| `fileformat` | ascii/binary | binary | Use `ascii` if you want to parse the trf |

## Pass 2: vidstabtransform
| Option | Default (ffmpeg 7.0) | Notes |
|---|---|---|
| `input` | transforms.trf | |
| `smoothing` | 15 (= 31-frame window) in ffmpeg; the README lists 10 | Window = 2*smoothing+1 frames. 30 is "smoother". 0 = static camera |
| `optalgo` | `opt` (global optimisation) in ffmpeg; README lists gauss | `gauss`, `avg` alternatives |
| `maxshift`/`maxangle` | -1 (unlimited) | Cap the correction to avoid wild warps |
| `crop` | keep | `black` shows borders |
| `relative` | 1 | |
| `zoom` | 0 | % extra zoom, + is in |
| `optzoom` | 1 (static optimal) | 2 = adaptive zoom (`zoomspeed`, default 0.25 %/frame) |
| `interpol` | bilinear | bicubic is slower and sharper |
| `tripod` | 0 | 1 = `relative=0:smoothing=0`; use with detect `tripod=N` |

**Defaults differ between the vid.stab README and the ffmpeg build.** Run `ffmpeg -h filter=vidstabtransform` on your machine and pin the values explicitly in scripts.

## Recommended commands
```bash
# Pass 1 (no output written)
ffmpeg -i in.mp4 -vf vidstabdetect=shakiness=8:accuracy=15:mincontrast=0.2:result=in.trf -f null -
# Pass 2 (always add unsharp after; recommended by both README and docs)
ffmpeg -i in.mp4 -vf "vidstabtransform=input=in.trf:smoothing=20:optzoom=1:interpol=bicubic,unsharp=5:5:0.8:3:3:0.4" \
  -c:v libx264 -crf 18 -preset slow -c:a copy out_stab.mp4
# Locked-off "tripod" look
ffmpeg -i in.mp4 -vf vidstabdetect=tripod=1:result=t.trf -f null -
ffmpeg -i in.mp4 -vf vidstabtransform=input=t.trf:tripod=1,unsharp=5:5:0.8:3:3:0.4 out_tripod.mp4
# Visual debug
ffmpeg -i in.mp4 -vf vidstabdetect=shakiness=5:show=1 debug.mp4
```

## Gotchas (from the README)
- Any filter that changes frame count, order or rate (`fps`, `select`, `mpdecimate`, `trim`, `-r`) **must be in both passes**. Otherwise you get "not enough transforms found, use last transformation!" and everything after that point is left unstabilised.
- Duplicate frames read as zero motion and cause periodic jerks. Run `mpdecimate` in both passes.
- Deinterlace (`yadif`) identically in both passes. For 10-bit 4:2:2 sources, add `format=yuv420p` in both passes.
- When stabilising a sub-clip, trim **before** pass 1 (e.g. `-ss/-to` on both passes) rather than stabilising the whole file.

## Using pass 1 as a shake detector
With `fileformat=ascii`, the trf holds per-frame local motion fields. A simpler route is `vidstabtransform=debug=1`, which writes `global_motions.trf` with per-frame global dx, dy and rotation. Shake score per shot:
1. Load the per-frame (dx, dy, angle) series.
2. Subtract a smoothed version (e.g. 1 s moving average) to remove intentional pans.
3. Take the RMS of the residual, normalised by frame width. High RMS means jittery footage.
Then decide: stabilise (moderate), keep (low), or reject (very high, or high blur too, which stabilisation cannot fix).

## Limitations
- It cannot remove motion blur baked into frames during shake. Combine with a blur score.
- Rolling-shutter wobble (jello) is not corrected. Use Gyroflow with gyro data for that.
- Heavy smoothing plus optzoom crops a lot. Check the effective zoom on wide shots.
