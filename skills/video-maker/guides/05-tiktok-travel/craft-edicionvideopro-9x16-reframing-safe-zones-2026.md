# Edición de Video Pro: 9:16 Aspect Ratio — Exact Pixels, Safe Zones & Setup in Every Editor

- **Author / publisher:** Edición de Video (edicionvideopro.com)
- **Date:** 24 March 2026 (footer says "last updated January 2026")
- **Source URL:** https://edicionvideopro.com/en/editing-techniques/916-aspect-ratio-guide-vertical-video-for-tiktok-reels/
- **Type:** Tutorial / reference
- **Auto-reframe comparison cross-referenced from:** ELEMENTS, "Comparing the Auto Reframe Functions in DaVinci Resolve and Premiere Pro" (Filip Milovanovic, 27 December 2024 — older, flagged) — https://elements.tv/blog/comparing-the-auto-reframe-in-davinci-resolve-and-premiere-pro/

## Why it's included
The most complete numeric reference for vertical delivery: per-platform safe zones, manual reframing methods, blurred-background settings and sequence setup in Premiere/Resolve/FCP/CapCut. The ELEMENTS test adds the only measured Premiere vs Resolve auto-reframe comparison we could find.

## Techniques
### 1. Delivery spec
- **1080×1920**, square pixels (2160×3840 for a 4K master). 30 fps (60 only for high action). H.264, **8–12 Mbps** for TikTok, AAC 128–192 kbps.

### 2. Safe zones (percent of frame)
| Platform | Blocked | Safe vertical band |
|---|---|---|
| TikTok | top 10%, bottom 20%, right 10% | 15–75% |
| Reels | top 8%, bottom 25%, right 12% | 15–70% |
| Shorts | top 12%, bottom 18%, right 8% | 18–80% |
- Main text 20–70% from top; captions around **65–70% from top**; CTAs no lower than 75%; subject's eyes 15–25% from top. Captions at least **48–60 pt** on a 1080-wide frame.
- Design to the Reels zone (strictest) if cross-posting.

### 3. Reframing horizontal footage — methods in order of preference
1. **Zoom and reposition:** scale **175–200%**, pan/tilt to the subject. Above ~200% pixelation shows on 1080p sources (4K sources give roughly twice the headroom). Cropping 16:9 to 9:16 discards 56–70% of the pixels.
2. **Animated pan:** same scale, position keyframes with ease — follows a walking subject or reveals a wide vista left-to-right.
3. **Vertical Ken Burns** on wides/stills: ~200% → 220–250% over 5–7 s.
4. **Split screen:** two clips stacked top/bottom, each scaled ~200% and cropped to half — good for before/after, two angles of one place, or reaction + view.
5. **Blurred background:** background copy at 100% with Gaussian blur **40–80**, opacity 70–85%, slightly desaturated; foreground at 95–100%. Use for wide panoramas/drone shots where cropping would destroy the composition. Other 2025–26 guides consider it acceptable for wides but say it reads as "repurposed" — use it for single shots, not a whole video. **Plain black bars always look amateur** and TikTok will letterbox a 16:9 upload with them.

### 4. Auto reframe tools
- **Premiere Pro Auto Reframe** (Effect Controls → Auto Reframe, or right-click sequence → Auto Reframe Sequence) gave steadier, more natural framing in the ELEMENTS test: 67 vs 80 keyframes on a 27 s montage, about 4 s vs 19 s processing on a 30 s 4K clip; settings for tracking speed, offset and scale.
- **Resolve Smart Reframe** (Inspector → Sizing; Studio only historically) panned between subjects and added motion to static shots. A 2025 Blackmagic forum thread says Resolve 20 still trails Premiere. Expect to clean up keyframes; lock static shots by deleting the added motion.
- **Rule:** auto-reframe as a first pass only; check every shot — locked-off landscape shots should stay locked.

### 5. Sequence setup
- **Premiere:** New Sequence → Custom, 1080×1920, 30 fps, square pixels; save as preset.
- **Resolve:** Project Settings (Shift+9) → Timeline Format 1080×1920 (Custom); set mismatched-resolution handling to "Scale full frame with crop" before reframing.
- **CapCut:** ratio icon (mobile) / ratio dropdown (desktop) → 9:16.
- If your upload shows bars, the export was 16:9 with a vertical image inside it — re-export at true 1080×1920.
