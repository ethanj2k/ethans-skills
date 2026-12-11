# YouTube Help: Recommended Upload Encoding Settings

- **Author / publisher:** Google / YouTube Help
- **Source:** https://support.google.com/youtube/answer/1722171?hl=en
- **Type:** Official platform specification
- **Why it's well regarded:** The authoritative baseline for YouTube delivery.

## Container
- **MP4**, no edit lists, **moov atom at the front (Fast Start)**.

## Audio
- **AAC-LC** (or Opus); **stereo** or stereo + 5.1; **48 kHz**.
- Bitrates: mono 128 kbps, **stereo 384 kbps**, 5.1 512 kbps.

## Video
- **H.264**, progressive (no interlacing), **High Profile**, 2 consecutive B-frames, **closed GOP of half the frame rate**, CABAC, **variable bitrate** (no cap required), **4:2:0**.
- **Frame rate: encode at the rate you shot** (24, 25, 30, 48, 50, 60 common). Deinterlace interlaced material (1080i60 -> 1080p30).

## Recommended video bitrates (SDR)
| Resolution | 24/25/30 fps | 48/50/60 fps |
|---|---|---|
| 2160p (4K) | 35-45 Mbps | 53-68 Mbps |
| 1440p | 16 Mbps | 24 Mbps |
| 1080p | 8 Mbps | 12 Mbps |
| 720p | 5 Mbps | 7.5 Mbps |
(HDR: 4K 44-56 / 66-85; 1080p 10 / 15 Mbps.)
- These are minimum-ish references; uploading higher gives YouTube a better source (see Frame.io export-myths guide).

## Colour
- SDR: tag **BT.709** primaries, transfer and matrix. YouTube assumes 709 if unspecified, converts full range to limited, and converts other spaces to 709. HDR has its own guide.

## Practical export recipe (consolidated)
- H.264 or ProRes master -> H.264 High, VBR 2-pass, 1080p ~ 16-20 Mbps or 4K ~ 45-60 Mbps, AAC 320-384 kbps 48 kHz, Rec.709 tags, same fps as timeline, loudness ~ -14 LUFS / -1 dBTP.
