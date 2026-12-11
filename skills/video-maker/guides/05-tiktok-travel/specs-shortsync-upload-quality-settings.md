# TikTok Video Quality Settings (2026): Upload HD Without Quality Loss

- **Author / publisher:** ShortSync (no byline; site contact "Hilma"), upload-tool vendor
- **Date:** Undated; titled 2026, © 2026
- **Source URL:** https://www.shortsync.app/guides/tiktok-video-quality-settings
- **Related (confirmed via search, not fetched):** Clipchamp "How to fix poor video quality on TikTok" (https://clipchamp.com/en/blog/poor-video-quality-tiktok/); Handler "Why do my TikToks post blurry?" (https://gethandler.ai/blog/why-do-my-tiktoks-post-blurry); FFmpeg Micro "FFmpeg HDR to SDR: stop iPhone uploads coming out gray" (https://www.ffmpeg-micro.com/blog/ffmpeg-hdr-to-sdr-stop-iphone-uploads-coming-out-gray)
- **Type:** Article (creator/vendor advice; no controlled tests)

## Why it's included
Blurry uploads are the most common TikTok quality complaint. This guide (and the related ones) collect the settings creators use to survive TikTok's re-encode. None publish side-by-side measurements, so treat as consensus, not proof.

## Techniques
### 1. Resolution: 1080x1920, not 4K
- TikTok plays back at 1080p max (consensus of ShortSync, Clipchamp, Handler, PostFast). 4K uploads are downscaled; some creators say the extra downscale pass makes them look worse. 720p uploads are upscaled and look soft.
- No official TikTok announcement of 1440p/4K playback was found as of October 2026. Creator "4K/120 fps upload methods" circulate but are unofficial workarounds.
- Shoot 4K for reframing room, deliver a clean 1080x1920.

### 2. Frame rate
- **30 fps** for slow, scenic or talking content; **60 fps** for fast motion and whip transitions.
- ShortSync claims 24/25 fps get extra compression. Unverified, and the API accepts 23–60 fps; but conforming to 30 is cheap insurance.

### 3. Bitrate and codec
- ShortSync: **10–15 Mbps** for 1080p30, **15–25 Mbps** for 1080p60. Another creator rule: 10–12 Mbps. PostFast: 6–8 Mbps. Conflict; higher is harmless as file sizes stay small.
- **H.264 in MP4**; skip HEVC even though it is accepted ("more reliably processed").
- Export in **Rec.709** SDR; non-standard colour profiles shift after re-encode.

### 4. Upload route and toggles
- On mobile, turn on **More options > "Allow high-quality uploads"** (sometimes labelled "Upload HD") every time; creators report app updates switching it off.
- On the web (tiktok.com / TikTok Studio) HD is reportedly on by default and files can be larger.
- Upload over Wi-Fi; never upload a file that has already been through another platform's compressor.
- If only you see blur, check **Data Saver** on the viewing device.

### 5. HDR (from related sources)
- iPhone 12+ records HLG/Dolby Vision 10-bit HEVC. If re-encoded without tone mapping, it looks grey and washed out; more bitrate does not fix it.
- TikTok accepts HDR and tone-maps itself, but results vary; convert to SDR yourself for control. FFmpeg chain (needs libzimg): `zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p` and tag output `-color_primaries bt709 -color_trc bt709 -colorspace bt709`.
- Check with ffprobe: HDR clips report `color_transfer=arib-std-b67` (HLG) or `smpte2084` (PQ).
