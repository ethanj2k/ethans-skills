# The Complete 2024 Premiere Pro Color Correction Guide

- **Author / publisher:** Jarle Leirpoll (author of *The Cool Stuff in Premiere Pro*), Frame.io Insider (Aug 2024)
- **Source:** https://blog.frame.io/2024/08/25/complete-2024-premiere-pro-color-correction-guide/
- **Type:** Long-form software-specific workflow guide
- **Why it's well regarded:** Leirpoll is one of the best-known Premiere Pro experts and trainers; this is the most complete guide to the 2024 Lumetri colour-management pipeline.

## 0. Set up before grading
- **Display Color Management: ON** (needs GPU acceleration). Extended Dynamic Range Monitoring only for HDR on an HDR display.
- **Viewer gamma** to match delivery: **2.2 web/computer**, **2.4 broadcast**, 1.96 only for QuickTime playback.
- **3D LUT interpolation: Tetrahedral** (less banding).
- **Auto Detect Log Video Color Space: ON** - uses colour-space transforms, more accurate than LUTs.
- Source clip **Input LUT: None** unless needed; override colour space only when misdetected.
- **Sequence colour space: Rec.709** for SDR; Rec.2100 HLG or PQ for HDR. Enable **Auto Tone Map Media** (tone-mapping: By Channel for log, Hue Preservation for iPhone HDR, Max RGB for PQ/HLG sources).

## 1. RAW: set source settings first (full bit-depth, free performance-wise).

## 2. Correct a "hero" shot
Choose a shot *typical* of the scene (not your prettiest). Order:
1. **Blacks** - neutralise and set on the **RGB Parade** (he prefers RGB Curves).
2. **Whites** - same.
3. **Gamma/mids** - by eye.
4. **Memory colours** (skin, foliage, sky) with secondaries.
5. **Key colours** (logos, props, costumes) with secondaries/masks.

**White balance tips:** Ctrl/Cmd-click with the eyedropper to sample a **5x5 pixel average**; or set **Temperature** until red and blue align on the parade, then **Tint** until green aligns. He finds the Auto button unreliable.
**Note:** Lumetri processes Whites/Blacks before other tone sliders - set them first.
**Saturation:** prefer **Vibrance** (protects skin and already-saturated colours).
**Curves:** Hue vs Sat/Hue/Luma, Luma vs Sat (e.g. desaturate shadows/highlights), Sat vs Sat.
**HSL secondaries:** pick colour (5x5), refine with +/- droppers, tune H/S/L ranges, denoise/blur the matte. Key *early* (right after input) so later exposure changes don't break the key. Add tracked masks to confine.

## 3. Match shots
- **Comparison View** (side-by-side / split); scopes follow the split - waveform best in vertical split.
- **Color Match** (Sensei): enable **Face Detection**; it doesn't touch saturation (fix that first); midtones usually need a manual tweak; crop the reference temporarily if highlights differ (sky vs ground); may reset HSL secondaries.

## 4. Creative look
- Put it on an **adjustment layer** above all clips. "You must balance your shots before you apply creative LUTs." Grade "under the LUT".

## 5. Legal levels
- **Video Limiter** on top adjustment layer as a safety net; for web clip at **100 IRE**; use EBU presets for broadcast. Turn Gamut Warning off before export.

## LUT housekeeping
- Install to `/Library/Application Support/Adobe/Common/LUTs/` (Mac) or `C:\Program Files\Adobe\Common\LUTs` (Win) in Technical/Creative subfolders.
- Batch input LUTs via a Lumetri preset containing only the LUT.
- Export LUTs as **.cube** (most compatible).
- **Don't put input (log) LUTs on adjustment layers** - Lumetri controls expect normal gamma.

## Performance
- Hide Lumetri Scopes when not needed (big GPU/CPU saving); shortcut for Bypass Lumetri; typed values can exceed slider limits.
