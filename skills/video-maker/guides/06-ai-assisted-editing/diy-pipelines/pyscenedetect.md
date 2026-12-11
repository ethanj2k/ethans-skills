# PySceneDetect: shot/scene boundary detection (CLI + Python API)

- **Author:** Brandon Castellano and contributors (open source, BSD-3)
- **Source:** https://www.scenedetect.com/docs/latest/cli.html and https://www.scenedetect.com/docs/latest/api.html (v0.7.1 docs)
- **Type:** Official documentation, CLI tool + Python library
- **Why it is well regarded:** It is the default open-source shot detector. It is pip-installable, works on CPU, exports straight to editor formats (EDL, FCPXML, OTIO), and is used inside many of the agent projects in this folder (e.g. OdakK/video_editor_agent).

## What it does
It reads a video and finds cuts (hard cuts, or fades with the threshold detector). It then outputs scene lists, thumbnails, split clips, or timeline files. In a pipeline it is the first "catalogue" step: one row per shot, plus representative keyframes for captioning and embedding.

## Detectors and defaults (0.7.1)
| Detector | Signal | Default threshold | Use for |
|---|---|---|---|
| `detect-content` | HSL frame difference | `-t 27.0` (0-255) | Ordinary hard cuts in edited material |
| `detect-adaptive` | Rolling average of content score (two pass) | `-t 3.0`, `--min-content-val 15.0`, `--frame-window 2` | **Handheld/action footage.** It reduces false cuts from camera motion |
| `detect-threshold` | Mean pixel intensity | `-t 12.0` | Fade to/from black |
| `detect-hist` | Y-channel histogram | `-t 0.05`, `--bins 256` | Alternative to content detection |
| `detect-hash` | Perceptual hash, Hamming distance | `-t 0.395`, `--size 16`, `--lowpass 2` | Fast and robust to small changes |

- To add edge detection to content/adaptive, the docs suggest starting from `--weights 1.0 0.5 1.0 0.2 --threshold 32`.
- Use `-l/--luma-only` for monochrome or low-saturation footage.

## Global options worth knowing
- `-m/--min-scene-len`: default 0.6 s. Raise it (e.g. `2s`) for travel and family footage to stop flash or whip-pan micro-scenes.
- `--drop-short-scenes` drops short scenes instead of merging them.
- `-d/--downscale`: downscale factor, chosen automatically. `-fs/--frame-skip` is faster but less accurate.
- `-s stats.csv` writes per-frame metrics. **Use it to tune thresholds**: plot `content_val` and pick a value just above the noise floor.
- `-b pyav|opencv|moviepy` selects the backend.

## Commands
```bash
pip install scenedetect[opencv]            # or scenedetect[opencv-headless]
# Catalogue a handheld clip: CSV + 3 thumbnails per shot + HTML contact sheet
scenedetect -i clip.mp4 -m 1.5s detect-adaptive list-scenes save-images -n 3 save-html
# Tune: write per-frame stats
scenedetect -i clip.mp4 -s clip.stats.csv detect-content
# Split losslessly but not frame-accurate (keyframe snaps)
scenedetect -i clip.mp4 detect-adaptive split-video --copy
# Split frame-accurately at high quality (re-encode, crf 17 slow)
scenedetect -i clip.mp4 detect-adaptive split-video -hq
# Export timelines for an NLE
scenedetect -i clip.mp4 detect-adaptive save-edl save-fcp --format fcpx save-otio
```
The `split-video` default ffmpeg args are `-map 0:v:0 -map 0:a? -map 0:s? -c:v libx264 -preset veryfast -crf 22 -c:a aac`.

## Python API
```python
from scenedetect import detect, AdaptiveDetector, split_video_ffmpeg
scenes = detect("clip.mp4", AdaptiveDetector(), show_progress=True,
                start_in_scene=True)  # whole clip = 1 scene if no cuts
rows = [(s.get_seconds(), e.get_seconds()) for s, e in scenes]
split_video_ffmpeg("clip.mp4", scenes)
```
- `detect()` accepts a list of paths, which are concatenated into one stream.
- It returns `list[tuple[FrameTimecode, FrameTimecode]]`.
- Pin `scenedetect<0.8` because the API is still evolving.
- Logging goes to the `pyscenedetect` logger. Call `scenedetect.init_logger(show_stdout=True)` to see it.
- (`get_seconds()` lives on `FrameTimecode`, documented on the Common API page.)

## Limitations and tips
- Raw camera clips (GoPro, phone) usually contain **no cuts at all**. Shot detection then acts as a sub-clip segmenter (pans, scene changes in a walk), and adaptive detection is the right detector.
- Expect false positives on flashes, fast pans and lighting changes. Expect misses on dissolves; use TransNetV2 for gradual transitions.
- `split-video --copy` snaps to keyframes. If an edit must be exact, re-encode or keep cut points as timecodes in an EDL/OTIO.
- Thumbnails from `save-images` are the natural input to CLIP/SigLIP embeddings, VLM captions and OCR.
