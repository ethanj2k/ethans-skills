# How to Match iPhone Footage to DSLR or Mirrorless Cameras

- **Author / publisher:** Absoluts (LUT/PowerGrade vendor) blog
- **Source URL:** https://absoluts-store.com/blogs/blog/match-iphone-footage-to-dslr-or-mirrorless-cameras
- **Date:** undated (c. 2025-2026; covers Apple Log 2 / iPhone 17 Pro)
- **Type:** Colour-grading workflow guide (vendor)
- **Related:** No Film School, "Color Match Your iPhone 12 Pro to Different Camera Profiles with FilmConvert or CineMatch" (https://nofilmschool.com/color-match-your-iphone-12-pro-different-camera-profiles-filmconvert-or-cinematch) - confirmed via search.

## Why it is well regarded
A clear, current, scope-based method for the most common hybrid-family-film problem: the parent's camera and everyone's phones look different. The workflow matches standard colourist practice (normalise -> balance -> one look).

## Workflow
1. **Shoot comparable sources.** Ideally log on both: Apple Log/Apple Log 2 on iPhone Pro (via Blackmagic Camera or Final Cut Camera for manual ISO/shutter/WB) and S-Log3/C-Log3/F-Log2/V-Log on the camera. Match frame rate, shutter angle and white balance across devices.
2. **Normalise to one colour space** (typically Rec.709 gamma 2.4): manufacturer LUT for the camera; CST or Apple Log->709 LUT for the iPhone. Never grade log before normalising.
3. **Match exposure and contrast first** using waveform/histogram side by side; adjust lift/gamma/gain starting with midtones; don't over-push contrast.
4. **Balance white point and saturation** on skin tones; check the vectorscope skin line or a grey card/white wall. Mirrorless often gives denser reds and less cyan than iPhone.
5. **One shared creative look** (single LUT or grade) over everything, then tweak outliers.
6. **Finish:** subtle grain helps glue sources together; export everything with the same colour space, gamma and bitrate.

## Mistakes to avoid
- Different LUTs per camera; ignoring small WB differences; **mixing HDR (iPhone HLG/Dolby Vision) and SDR Rec.709 in one timeline**; trusting auto-match alone.

## Note for non-log phone footage
Many editors turn iPhone HDR video off (Settings > Camera > Record Video > HDR) for family projects, or convert HLG to Rec.709 on import, because HDR clips look blown-out next to SDR camera footage in many editors (noted in search results from LUT creators and the Blackmagic forum).
