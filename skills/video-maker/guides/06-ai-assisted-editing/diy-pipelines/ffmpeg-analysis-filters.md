# FFmpeg analysis filters for a footage pipeline (select/scene, I-frames, scdet, blurdetect, freezedetect, silencedetect, mpdecimate)

- **Author:** FFmpeg developers
- **Source:** https://ffmpeg.org/ffmpeg-filters.html (sections: select/aselect, scdet, blurdetect, freezedetect, silencedetect, mpdecimate, thumbnail, tile). Option defaults below were checked against `ffmpeg -h filter=<name>` on ffmpeg 7.0.2.
- **Type:** Official reference documentation
- **Why it is well regarded:** It is the canonical reference. Every DIY pipeline ends up shelling out to ffmpeg, and these filters do cheap single-pass analysis without Python.

## Frame sampling (for thumbnails, CLIP, VLM captions, OCR)
```bash
# 1 frame per second (or fps=1/5 for one every 5 s)
ffmpeg -i in.mp4 -vf fps=1 -q:v 2 frames/%06d.jpg
# Only I-frames (keyframes): cheap, encoder-chosen sampling
ffmpeg -skip_frame nokey -i in.mp4 -vf "select='eq(pict_type\,I)'" -fps_mode vfr kf/%05d.jpg
# Scene-change frames; the docs call 0.3-0.5 "generally a sane choice"
ffmpeg -i in.mp4 -vf "select='gt(scene\,0.4)',showinfo" -fps_mode vfr sc/%05d.jpg
# At most one frame every 10 s (from the docs' examples)
ffmpeg -i in.mp4 -vf "select='isnan(prev_selected_t)+gte(t-prev_selected_t\,10)'" -fps_mode vfr t/%05d.jpg
# Contact sheet of the first scene changes (docs example)
ffmpeg -i video.avi -vf "select='gt(scene\,0.4)',scale=160:120,tile" -frames:v 1 preview.png
```
- `showinfo` prints `pts_time` for each kept frame to stderr. Parse it to map files back to timestamps.
- `-fps_mode vfr` is the modern spelling of `-vsync vfr`.

## scdet (scene-change detection with a score)
- `scdet=threshold=10` (range 0-100, default 10). `sc_pass=1` passes only scene-change frames.
- It writes `lavfi.scd.score` and `lavfi.scd.time` frame metadata.
```bash
ffmpeg -i in.mp4 -vf "scdet=t=10,metadata=print:file=scd.txt" -f null -
```

## blurdetect (no-reference blur metric)
- It is based on Marziliano et al., "A no-reference perceptual blur metric". It uses Canny edges and measures edge width.
- Options: `low` (default 20/255), `high` (default 50/255), `radius` (default 50), `block_pct` (default 80), `block_width` and `block_height` (default -1 = whole frame), `planes` (default 1 = luma).
- Docs example: `blurdetect=block_width=32:block_height=32:block_pct=80`, which scores the 80% most significant 32x32 blocks.
```bash
ffmpeg -i in.mp4 -vf "blurdetect=block_width=32:block_height=32,metadata=print:file=blur.txt" -f null -
```
The per-frame value (`lavfi.blur`) rises as frames get blurrier. Average it per shot and compare against your own footage's distribution rather than using a fixed constant.

## freezedetect (frozen or static video)
- `n` (noise tolerance, default 0.001) and `d` (minimum duration, default 2 s).
- It flags camera-on-the-table or lens-cap segments, and frozen frames in captures.

## silencedetect (audio-based cut candidates)
- `n` (noise tolerance, default 0.001 amplitude; dB also accepted, e.g. `n=-35dB`), `d` (minimum duration, default 2 s), `m` (per-channel).
```bash
ffmpeg -i in.mp4 -af silencedetect=n=-35dB:d=0.5 -f null - 2>&1 | grep silence_
```

## mpdecimate (drop near-duplicate frames)
- `hi` (default 768), `lo` (default 320), `frac` (default 0.33), `max`, `keep`.
- Use it before OCR or captioning to skip static frames. Use it in both vidstab passes if the source has duplicated frames.

## Tips
- Many analysis filters only write metadata. Use `metadata=print:file=x.txt` or `ametadata=print` to dump it, and run with `-f null -`.
- Add `-an` or `-vn` and scale down (`scale=640:-2`) before analysis filters to speed them up.
- Expressions inside `select` need commas escaped as `\,`.
