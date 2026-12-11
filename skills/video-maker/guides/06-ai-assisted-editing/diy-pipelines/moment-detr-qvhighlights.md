# QVHighlights / Moment-DETR: query-based moment retrieval and highlight detection

- **Authors:** Jie Lei, Tamara L. Berg, Mohit Bansal (UNC). "QVHighlights: Detecting Moments and Highlights in Videos via Natural Language Queries", NeurIPS 2021, arXiv:2107.09609
- **Source:** https://github.com/jayleicn/moment_detr
- **Type:** Research paper + dataset + code (MIT code; annotations CC BY-NC-SA 4.0)
- **Why it is well regarded:** It defined the joint benchmark (moment retrieval + per-clip saliency) that most later highlight-detection research reports on. The repo includes a **run-on-your-own-video** demo.

## What it gives you
For a text query ("the couple cutting the cake"), it outputs:
- ranked moments `[start_sec, end_sec, score]`
- a **saliency score for every 2-second clip**, which works as a query-conditioned highlight curve

## Running on your own video
```bash
pip install ffmpeg-python ftfy regex
PYTHONPATH=$PYTHONPATH:. python run_on_video/run.py
# edit run_example() in run_on_video/run.py for your own video + queries
```
The demo checkpoint uses CLIP image and text features only. Full training uses SlowFast + CLIP features from HERO_Video_Feature_Extractor (about 8 GB download). Training takes about 4 h on one 2080Ti for 200 epochs.

## How to use it in a DIY editor
- Generate queries from your intent ("kids laughing", "drone shot of coastline") or from an LLM storyboard. Use the saliency curve to choose **which 2 s windows** inside a long shot to keep.
- Fuse it with other scores: `final = a*saliency + b*audio_energy + c*face_present - d*shake - e*blur`.

## Limitations
- The demo's top-ranked prediction can be wrong (the ground-truth moment ranked 3rd in the README's example). Treat it as re-ranking candidates, not ground truth.
- 2 s granularity. Old environment (Python 3.7, PyTorch 1.9, CUDA 11).
- Trained on YouTube vlogs and news. Domain shift to home video is real.
- Annotations are non-commercial. Newer research models built on this benchmark exist, but this repo is the one with a usable own-video demo.
