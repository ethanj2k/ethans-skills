# You're Mastering for the Wrong Platform: The 2026 LUFS Reality Check

- **Author / publisher:** Florencia Flores, NotNoise
- **Date:** 26 May 2026
- **Source URL:** https://notnoise.co/blog/mastering-for-streaming-2026
- **Related (confirmed via search, not fetched):** MixingAndMastering.ai "TikTok and Reels loudness: the -14 LUFS target" (https://mixingandmastering.ai/blog/lufs-for-tiktok-and-reels); SongBrain LUFS guide 2026 (https://www.songbrain.ai/guides/lufs-for-spotify-and-tiktok); OpusClip loudness normalisers (https://www.opus.pro/blog/best-loudness-normalizers); APU Software (https://apu.software/tiktok-instagram-reels-loudness/)
- **Type:** Article (music-mastering focus; informal measurement, no method published)

## Why it's included
TikTok publishes no loudness spec. This is the most recent piece that argues a position (TikTok normalises, roughly -14 to -16 LUFS) and explains where the louder "-9 to -12 LUFS" advice comes from. The related sources show how far opinions spread.

## Techniques
### 1. What TikTok does (disputed)
- NotNoise: TikTok **normalises on**, approx **-16 LUFS integrated, -1 dBTP**; informal checks of published tracks landed "-14 to -16" every time. Reels ~-16; YouTube -14.
- MixingAndMastering.ai: -14 LUFS with a playback gain offset, -1 dBTP.
- SongBrain: **no** in-feed normalisation, so hot -7 to -8 LUFS masters win. OpusClip: aim -10 to -12.
- No source publishes a controlled upload-and-measure test. **Treat TikTok normalisation as unconfirmed.**

### 2. Why "-9 to -12 LUFS" circulates
- NotNoise argues it confuses short-term loudness with integrated loudness; a -9 LUFS mix would just be turned down ~7 dB and sound squashed. (Its claim that TikTok shows short-term loudness in a creator dashboard could not be confirmed.)

### 3. Practical target for travel TikToks
- Mix to **-14 LUFS integrated, true peak -1.5 dBTP** (allow ~1–2 dB headroom because AAC re-encode raises peaks). This is safe if TikTok normalises and still competitive if it doesn't.
- If voice-over carries the video, keep dialogue ~-14 to -16 LUFS short-term and duck music 8–12 dB under speech (house craft, not from this source).
- Measure after the AAC encode, not on the WAV: `ffmpeg -i master.mp4 -af ebur128=peak=true -f null -`.
- FFmpeg two-pass `loudnorm` with `I=-14:TP=-1.5:LRA=11` gets there reliably.
