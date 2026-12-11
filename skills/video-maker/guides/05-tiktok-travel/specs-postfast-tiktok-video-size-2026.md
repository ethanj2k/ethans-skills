# TikTok Video Size and Aspect Ratio: 1080x1920 (9:16)

- **Author / publisher:** PostFast (postfa.st), scheduling-tool vendor
- **Date:** Last verified 25 September 2026 (changelog on page)
- **Source URL:** https://postfa.st/sizes/tiktok/video
- **Type:** Article / spec aggregator (cites TikTok Help Centre, developer docs and ads specs)

## Why it's included
The most recently re-verified spec summary found, with a dated changelog and honest flags on which numbers are not on any official TikTok page. Useful for upload-route limits (app vs web vs API) that TikTok does not publish.

## Techniques
### 1. Resolution and frame rate
- Export **1080x1920, 9:16**. 1920x1080 and 1080x1080 are accepted but letterboxed and tend to get less watch time.
- 4K is accepted but **compressed to 1080p**; the page advises exporting at 1080p.
- **30 fps** for most content, **60 fps** for action.
- Codec H.264 video + AAC audio, MP4 preferred (MOV accepted).
- Bitrate suggestion **6–8 Mbps** at 30 fps. (Conflicts with ShortSync's 10–15 Mbps; see that file.)

### 2. File size by upload route (unofficial, flagged by the page itself)
- iOS app ~**288 MB**; Android app ~**72 MB**; web uploader **4 GB**; Content Posting API **4 GB** (API figure is official).
- Other search results give the web limit as ~10 GB or ~500 MB; no official figure exists. A travel master at 1080p30 for 60–90 s is well under 200 MB, so this rarely matters. For long videos, upload from the computer (TikTok Studio).

### 3. Duration
- Minimum **3 s**; upload maximum **60 min** (may vary by region/account); in-app recording 10 min; API 10 min.
- Changelog: 10-minute uploads for all users from 2024; web uploads to 60 min from 2025.
- Engagement guidance quoted: 15–30 s; TikTok's ad guidance 21–34 s.

### 4. Safe zones (scaled from TikTok's 720x1280 ad template)
- Top 12.5% (**160 px** at 720x1280 = **240 px** at 1080x1920), bottom 34% (**440 px** = **660 px** at 1080x1920), sides **80 px** (= **120 px**), plus the right-hand button column.
- This matches the BreakReach reading of TikTok's own ad template (240 top / 660 bottom / 120 sides). It is much more conservative than organic estimates (see `specs-ignite-safe-zones-tiktok-reels.md`).

### 5. Captions
- This page says captions up to **2,200 characters**; most other 2026 sources and creator reports say **4,000**. Conflict: check the counter in the upload screen.
- HDR and cover-image size are not covered.
