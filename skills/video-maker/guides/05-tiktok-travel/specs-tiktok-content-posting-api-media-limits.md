# Content Posting API: Media Transfer Guide (media restrictions)

- **Author / publisher:** TikTok for Developers
- **Date:** Undated page (live as of 7 October 2026)
- **Source URL:** https://developers.tiktok.com/doc/content-posting-api-media-transfer-guide
- **Type:** Official docs

## Why it's included
The developer docs are the only official TikTok page that states accepted codecs, frame-rate limits and maximum pixel dimensions for organic video and photo posts. Scheduling tools and "post from CapCut/desktop" flows use this pipeline, so it defines what TikTok will ingest.

## Techniques
### 1. Video ingest limits
- Containers: **MP4 (recommended)**, WebM, MOV.
- Codecs: **H.264 (recommended)**, H.265, VP8, VP9.
- Frame rate: **23 fps minimum, 60 fps maximum**. So 24/25/30/50/60 are all accepted; 120 fps masters are out of range; 23.976 sits at the edge, so conform to 24, 25 or 30 to be safe.
- Picture size: each side **360–4096 px**. A 2160x3840 (4K vertical) file is accepted on ingest; a 1440x2560 file is accepted. Ingest acceptance is not the same as playback resolution (see quality file: third-party sources say playback is capped at 1080p).
- File size: **up to 4 GB**.
- Duration via API: up to **10 minutes**; every creator can post 3 min, some get 5 or 10 min. Longer uploads (up to 60 min) are only via the app or web uploader.

### 2. Chunked upload (only relevant if scripting uploads)
- Chunks 5–64 MB (final chunk up to 128 MB); 1–1000 chunks; uploaded sequentially. Files under 5 MB go in one request.

### 3. Photo posts (Photo Mode via API)
- Formats: **JPEG or WebP** (PNG not listed for the API).
- Maximum picture size **1080p**; maximum **20 MB per image**.
- Photo count is not on this page; third-party guides consistently say **up to 35 images**.

### 4. What this means for the master
- Deliver MP4, H.264 High profile, 30 or 60 fps CFR, yuv420p, 1080x1920. It is inside every limit here and avoids relying on H.265 handling.
