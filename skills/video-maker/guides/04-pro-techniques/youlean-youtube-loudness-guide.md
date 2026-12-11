# How to Edit a Video to Achieve Good Audio Loudness on YouTube

- **Author / publisher:** Youlean (makers of the free Youlean Loudness Meter)
- **Source:** https://youlean.co/how-to-edit-a-video-to-achieve-good-audio-loudness-on-youtube/
- **Type:** Article / loudness workflow
- **Why it's well regarded:** Youlean Loudness Meter is one of the most widely used free LUFS meters; the article is the go-to explanation of YouTube's -14 LUFS normalisation for video creators.

## Targets
- **Integrated loudness ~ -14 LUFS**, **true peak <= -1 dBTP**.
- Slightly under (-15/-16) is fine but plays quieter. Over -14 is safe-ish: YouTube turns it down - just respect the true-peak ceiling.
- **Don't deliver broadcast -23/-24 LUFS to YouTube** - it will sound too quiet next to other videos.

## How YouTube normalisation works
- YouTube measures integrated loudness after upload and applies gain at playback.
- **It only turns loud videos down, never quiet ones up.** It doesn't compress - it just lowers volume. Your file isn't altered.

## The most important point: consistency
- Keep voice, music, intro and outro at **similar loudness** throughout.
- Common mistake: loud music intro/outro + quieter speech. The loud parts raise the integrated value, so after normalisation **the voice ends up too quiet**. You can hit -14 integrated and still have this problem - look at the loudness-over-time graph, not just the number.
- Test on laptop speakers and headphones (phones compress through their speakers and hide problems).

## Measuring
- Use a meter with a history graph (e.g. Youlean); analyse the **entire** file (it can read MP4 directly).
- Roughly 1 dB of gain ~ 1 LU of loudness (approximately).

## "Stats for nerds" check
- Right-click a YouTube video -> Stats for nerds -> "content loudness".
- Example: a video at -22.2 LUFS shows **-8.2 dB** (8.2 dB under target) - a red flag. A couple of dB under is minor; near 0 dB is well matched.

## Workflow
1. Mix for consistent loudness (intro/outro matched to voice).
2. Compress if needed to lift quieter material.
3. Add a **true-peak limiter at -1 dBTP** on the master and raise gain.
4. Aim ~-14 LUFS integrated without over-limiting.
5. Measure the full export and inspect the graph for spikes/dips before uploading.
