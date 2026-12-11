# MoviePy v2: Python compositing for assembly, titles and captions

- **Author:** Zulko and contributors, MIT
- **Source:** https://zulko.github.io/moviepy/getting_started/quick_presentation.html (v2 docs; see also the "Updating from v1.X to v2.X" guide)
- **Type:** Official docs
- **Why it is well regarded:** It is the most approachable Python API for "load clips, trim, overlay text, concatenate, write MP4". Many AI-editor prototypes use it for the final assembly step.

## v2 basics
```python
from moviepy import VideoFileClip, TextClip, CompositeVideoClip, concatenate_videoclips
a = VideoFileClip("GX010123.MP4").subclipped(10, 20).with_volume_scaled(0.8)
title = (TextClip(font="Inter-Bold.ttf", text="Day 3 - Amalfi", font_size=70, color="white")
         .with_position("center").with_duration(3))
opener = CompositeVideoClip([a.subclipped(0, 3), title])
final = concatenate_videoclips([opener, a.subclipped(3, 10)])
final.write_videofile("out.mp4", codec="libx264", audio_codec="aac", fps=30)
```
- **v2 renames:** `subclip` became `subclipped`, and `set_*` became `with_*`. These are breaking changes from v1, so old tutorials won't run unchanged. Effects are applied via `with_effects([...])` in v2. `TextClip` needs an explicit font file.

## When to use it, and when not (from the docs)
- **Use** for automated composition: titles, captions, simple transitions, server-side batch generation.
- **Don't use** for frame-by-frame analysis (use OpenCV), simple conversions or concatenation (plain ffmpeg is faster and lighter), streaming, multi-frame processing like stabilisation, or more than about 100 simultaneous sources (memory).

## Tips
- Decode-heavy work happens through ffmpeg pipes with NumPy frames in Python, which makes it slow for long timelines. Let ffmpeg do the bulk cutting and concat, and use MoviePy only for the parts that need compositing.
- Close clips (`clip.close()`) in batch jobs to release ffmpeg readers.
