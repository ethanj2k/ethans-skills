# Final Cut Pro User Guide: Correct Shaky Video, Balance Color and Match Color

- **Author / publisher:** Apple (Final Cut Pro for Mac User Guide)
- **Source URLs:**
  - https://support.apple.com/guide/final-cut-pro/correct-shaky-video-verbacf92b/mac
  - https://support.apple.com/guide/final-cut-pro/match-color-between-clips-verbbd35b3e/mac
  - https://support.apple.com/guide/final-cut-pro/balance-a-clips-colors-verbbd363f5/mac
- **Type:** Official software documentation

## Why it is well regarded
Primary-source documentation for the two most common fixes in phone-plus-camera family footage: shake and mismatched colour between devices.

## Stabilisation and rolling shutter
1. Select the clip in the timeline. Corrections apply to **whole clips**, so first **blade out just the shaky section** - faster and higher quality.
2. Inspector (Cmd-4) -> Video -> Stabilization / Rolling Shutter.
3. **Stabilization:** analyses camera motion, then applies a compensating transform per frame.
   - *Automatic* picks a method.
   - *InertiaCam* - for footage with intentional pans/zooms; one **Smoothing** slider; may offer **Tripod Mode** (simulates a locked-off camera - great for a handheld shot of a cake being blown out).
   - *SmoothCam* - separate **Translation**, **Rotation** and **Scale** smoothing (0 = off).
4. **Rolling Shutter** reduces the wobble/skew CMOS phone sensors produce with fast motion.
5. **Avoid black edges:** lower smoothing values, cut the worst shake (look for "Excessive Shake" tags in the timeline index), or crop in.

## Colour: recommended order
Apple's colour-correction overview recommends **Balance Color (incl. white balance) -> Match Color -> manual correction if needed**.

### Balance Color
- Select clip(s); optionally park the playhead on a well-balanced reference frame; Modify > Balance Color (Opt-Cmd-B). If the clip was colour-analysed on import, FCP picks the most neutral frame automatically. Toggle in Video inspector > Effects.

### Match Color
1. Select the clip to change; park the playhead on the frame to adjust.
2. Modify > Match Color (Opt-Cmd-M) - viewer splits.
3. Skim any clip (e.g. the main camera shot) and click to preview its look on your clip.
4. Apply Match. Refine in the Color inspector (exposure, contrast, highlights, black point, shadows, saturation, warmth/tint per range).
- Copy the effect to other clips from the same device/scene.
- You can match to an imported still that has the look you want.
- Adding via Modify/Enhancements replaces an existing Match Color; drag from Effects to stack.
