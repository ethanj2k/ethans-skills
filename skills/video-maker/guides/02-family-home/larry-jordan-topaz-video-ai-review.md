# Review: Topaz Video AI - A Deinterlace and Up-Scale Wonder

- **Author / publisher:** Larry Jordan (long-time Apple/Final Cut trainer), larryjordan.com
- **Source URL:** https://larryjordan.com/articles/review-topaz-video-ai-a-deinterlace-and-up-scale-wonder/
- **Date:** 1 April 2023 (caution added 16 May 2023)
- **Type:** Expert software review with benchmarks

## Why it is well regarded
Larry Jordan is one of the most respected post-production educators; he tested real NTSC DV home-video-style material and timed every operation, giving rare practical numbers.

## Key findings and workflow
- The deinterlacer alone is "outstanding" - worth the price - but it "works magic, not miracles": source flaws like ringing survive, and AI can invent artefacts (a sixth finger). Check faces and hands.
- **Two passes beat one:** (1) deinterlace at original size, export; (2) remove motion blur and upscale **2x**. Larger than 2x disappoints; "SD to 4K will not look good, no matter what software."
- When using the Deinterlace preset, reset output size to original so you don't upscale by accident.
- Preview (2 s default) in side-by-side/split view; trim/crop to process only what you need; disable live preview for speed.
- **Batch:** identical settings across 81 clips took minutes to set up; render took hours.
- Tell the software honestly that the input is low quality - commenters report better results.
- Run Topaz **before** the NLE if you're adding titles/effects.
- Output default ProRes 422 LT; H.264/HEVC outputs are several times bigger than DVD sources.
- **Don't use its stabiliser** - 20-50 min per source minute with no visible gain; Final Cut did it in seconds.

## Benchmarks (M1 Pro, minutes of processing per minute of NTSC DV)
- Deinterlace only: 2.5. Deinterlace + upscale single pass: 4.1; two passes: 6.8. Deblur: ~10.5-11. Slow-mo is very expensive (13-47). Old Intel i5 iMac ~5x slower.
- Hardware: Apple silicon or a strong Nvidia GPU; 32-64 GB RAM; 1-2 TB working storage.
- Upscaled clips can look slightly desaturated - add a touch of vibrance afterwards.
