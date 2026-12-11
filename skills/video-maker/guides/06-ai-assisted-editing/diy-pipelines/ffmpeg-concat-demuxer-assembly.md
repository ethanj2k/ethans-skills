# FFmpeg concat demuxer (and segment-then-concat assembly)

- **Author:** FFmpeg developers
- **Source:** https://ffmpeg.org/ffmpeg-formats.html#concat-1 (the "Virtual concatenation script demuxer")
- **Type:** Official reference documentation
- **Why it is well regarded:** It is the standard lossless way to join segments. The video-use agent skill (see `video-use-browser-use.md`) makes "extract each segment, then concat with `-c copy`" a hard rule, because it avoids re-encoding twice.

## Script format
```
ffconcat version 1.0
file 'seg_001.mp4'
file 'seg_002.mp4'
# optional per-file directives
file '/abs/path/raw.mp4'
inpoint 12.480
outpoint 17.920
```
- Directives are `file`, `ffconcat version 1.0` (must be exactly the first line for auto-detection), `duration`, `inpoint`, `outpoint`, and others.
- All files must share the same streams: codec, time base, resolution, pixel format and audio layout.
- `inpoint` and `outpoint` work best with intra-frame codecs. With long-GOP H.264/HEVC you get extra packets before the in point, so cuts are not frame-accurate.

## Recommended assembly pattern for an edit decision list
1. **Extract each kept range with a re-encode**, so every segment starts on a keyframe and shares identical encode settings. Apply per-segment fixes here: stabilise, grade, 30 ms audio fades.
```bash
ffmpeg -ss 12.48 -to 17.92 -i raw.mp4 \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:-1:-1,fps=30,format=yuv420p" \
  -af "afade=t=in:st=0:d=0.03,afade=t=out:st=5.41:d=0.03,aresample=48000" \
  -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k seg_001.mp4
```
2. **Concatenate losslessly:**
```bash
ffmpeg -f concat -safe 0 -i list.ffconcat -c copy joined.mp4
```
3. **Add overlays or subtitles last** (one more encode), then loudness-normalise. For example, use two-pass `loudnorm` to -14 LUFS for web.

## Gotchas
- `-safe 0` is needed for absolute paths.
- Mixed frame rates or sample rates across segments cause drift or stutter. Normalise them in step 1.
- Putting `-ss` before `-i` gives fast seeking. With re-encoding it is frame-accurate in modern ffmpeg.
