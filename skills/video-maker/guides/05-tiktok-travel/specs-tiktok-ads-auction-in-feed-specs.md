# TikTok Auction In-Feed Ads: Video Specifications (TikTok Ads Help Centre)

- **Author / publisher:** TikTok for Business (TikTok Ads Help Centre)
- **Date:** Last updated June 2026 (shown on page; fetched 7 October 2026)
- **Source URL:** https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads (also reached via https://ads.tiktok.com/help/article/video-ads-specifications)
- **Type:** Official docs

## Why it's included
This is the only page where TikTok itself publishes hard video numbers (minimum resolution, file size, bitrate floor) and official safe-zone overlay files. Organic posts have no equivalent spec page, so this is the closest official baseline for a travel TikTok master.

## Techniques
### 1. Resolution and aspect ratio (non-Spark ads)
- 9:16 vertical is the recommended ratio; minimum **540x960**.
- 16:9 minimum 960x540; 1:1 minimum 640x640.
- No maximum resolution and no frame rate are stated. 1080x1920 is not written here as a requirement; it comes from third-party guides (see other `specs-` files).

### 2. Container, size, length, bitrate
- Containers: .mp4, .mov, .mpeg, .3gp, .avi.
- File size: **500 MB or less** (ads only; organic limits are different and unofficial).
- Duration: up to **10 minutes** for non-Spark ads; Spark Ads (boosting an organic post) show "no restrictions".
- Bitrate: at least **516 kbps**. Treat this as a rejection floor, not a target.
- Codecs and audio requirements are **not stated** on the June 2026 page. Third-party summaries say "H.264/H.265 + AAC"; that is not confirmed on the official page.

### 3. Safe zone (official overlay files)
- TikTok does not publish fixed pixel margins. It says the safe zone depends on dimension, caption length and any add-ons, and the in-Ads-Manager preview may differ slightly from a real phone.
- Download the ZIP overlays from the page: "In-Feed Standard" (LTR, all regions except Arabic) and "In-Feed with Anchor" (use if an anchor/link bar is shown); Arabic RTL versions also exist.
- Ad overlays reserve extra space at the bottom for the Sponsored label and CTA button, so they are more conservative than an organic post needs. Using them for organic travel posts is the safe choice.

### 4. Captions and profile (ads)
- Spark Ads take the caption from the organic post; a maximum of **4 lines** show (emojis count).
- Non-Spark captions use a fixed white font; no links, @ or hashtags.
- Profile image 98x98, key content within the central 66x66.

### 5. Related ad formats (from search summaries, not fetched)
- Reserved In-Feed and TopView ads reportedly need **2,500 kbps minimum**, 5–60 s, sound on, under 500 MB. Sources disagree on TopView minimum resolution (540x960 vs 1080x1920).
