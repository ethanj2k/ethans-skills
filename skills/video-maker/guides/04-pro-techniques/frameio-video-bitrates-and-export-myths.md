# Video Bitrates and Export Myths

- **Author / publisher:** Jarle Leirpoll, Frame.io Insider (Feb 2024)
- **Source:** https://blog.frame.io/2024/02/26/video-bitrates-and-export-myths/
- **Related:** "H264? ProRes? DNxHD? How to Choose the Right Codec" https://blog.frame.io/2017/02/15/choose-the-right-codec/ (confirmed via search)
- **Type:** Long-form technical article
- **Why it's well regarded:** Busts common export myths with measured numbers; written by a leading Premiere Pro author and trainer.

## Fundamentals
- File size = bitrate x duration. Bitrate alone doesn't define quality - codec, bit depth, chroma and **content complexity** matter. Foliage, confetti, water, handheld phone footage and grain need far more bits than static shots.
- MOV vs MP4 are containers - no quality difference.
- **Don't cap export bitrate at the camera bitrate** - grading, graphics and transitions need more.

## Reference bitrates (1080p 29.97, approx.)
ProRes 422 HQ 220 Mbps / 422 147 / LT 102 / Proxy 45; DNxHR HQ 208; Premiere H.264 "High Quality 1080p" 20; Premiere YouTube 1080p preset 16; Premiere HQ 2160p 80.

## Encoding choices
- **VBR** allocates bits by complexity (normal for web); **CBR** for broadcast/predictable streams or when VBR starves shadows.
- **2-pass** helps mainly at low bitrates; above ~10 Mbps for 1080p differences are hard to see except in detailed, high-motion content.
- Hardware encoders = speed over quality (some are 4:2:0 only); software 2-pass is better at the same bitrate.
- UHD needs a bit less than 4x HD bitrate for equal quality. A good HD file beats a starved UHD one. Avoid interlacing.

## The pro delivery workflow
1. Set preview codec to ProRes 422/HQ (or DNxHR), render previews; **export a ProRes (or DNxHR) master** - also your archive (optionally with stems).
2. Enable **Render at Maximum Depth** and **Use Maximum Render Quality**; in Premiere switch ProRes presets to **16-bit** to get true 10-bit and avoid banding.
3. Make the H.264 from the master - optionally with **Handbrake or Shutter Encoder** (FFmpeg-based), which can beat Media Encoder.

## Platforms
- Viewers never see your upload; platforms re-encode it - "Better originals make better copies!"
- Ignore low platform minimums (YouTube 8 Mbps, Facebook 3-6 Mbps); upload the best quality time/storage allow (YouTube limit 256 GB).
- **ProRes HQ uploads re-encode better than H.264** at the same delivered quality.
- **Upscaling HD to 4K for YouTube** can trigger its better codec (VP9/AV1) - test it.
- **Denoise before export** (YouTube itself advises this); confetti/particles break down on social no matter what.
- Check what YouTube delivered with **Stats for nerds**; inspect files with **MediaInfo**.
