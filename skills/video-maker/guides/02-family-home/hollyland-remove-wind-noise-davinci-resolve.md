# How to Get Rid of Wind Noise in DaVinci Resolve (Step-by-Step)

- **Author / publisher:** Hollyland (wireless-mic maker) Creator Hub blog
- **Source URL:** https://store.hollyland.com/blogs/creator-hub/get-rid-of-wind-noise-in-davinci-resolve
- **Date:** 5 May 2026
- **Type:** Audio-repair tutorial

## Why it is well regarded
Wind and handling noise ruin more outdoor family audio (beach, park, ski trips) than anything else. This gives exact frequencies and settings using tools in the **free** version of Resolve, in a sensible order.

## Method 1 - High-pass filter (light wind)
1. Fairlight page -> select clip/track -> enable EQ.
2. Band 1 -> High Pass; start cutoff at **80 Hz**; slope 12 dB/oct (moderate) or 24 dB/oct (steep).
3. Play and raise the cutoff toward **120 Hz** until rumble stops; back off if voices thin out.
4. Voice reference: male fundamentals ~85-100 Hz, female ~165-255 Hz; children higher still - so kids' voices tolerate a more aggressive cut.

## Method 2 - Fairlight Noise Reduction (moderate/heavy wind)
1. Effects Library (Shift+8) -> "Noise Reduction" onto clip/track.
2. Find 0.5-1 s of wind-only audio, play it, press **Learn**, then Learn again to lock.
3. On a dialogue section raise **Reduction** until wind drops, then ease back; set **Threshold** to trigger on gusts. Start ~40-65 %.
4. If voices sound watery/robotic, reduce. (De-Hum is for 50/60 Hz electrical hum, not wind.)
5. Optional (from Resolve guides found in search): toggle "listen to noise only" - if you hear words, you're removing too much.

## Method 3 - Parametric notch (finishing)
- Narrow bell band, -6 dB, sweep 200-600 Hz to find boxiness/turbulence; settle at -3 to -6 dB. 200-300 Hz boomy; 300-500 Hz turbulence masking voice; 500-600 Hz residual gust warmth.

## Order and versions
- Light wind: high-pass only. Heavy: high-pass -> noise reduction -> notch.
- Studio-only extras: AI **Voice Isolation** (Inspector > Audio; moderate settings keep kids' voices natural), Spectral Recovery for clipped audio.
- Prevention beats cure: furry windscreen ("dead cat"), angle the mic away from wind.
