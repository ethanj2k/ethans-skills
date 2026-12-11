# Deinterlace and Upscale Noisy Footage (Topaz Video)

- **Author / publisher:** Topaz Labs (official documentation)
- **Source URL:** https://docs.topazlabs.com/video-ai/how-to-guide/restore-and-upscale-noisy-footage
- **Type:** Official software how-to
- **Related (confirmed via search):** Topaz Community thread "Best workflow for restoring S-VHS video" (https://community.topazlabs.com/t/best-workflow-for-restoring-s-vhs-video/83407)

## Why it is well regarded
Topaz Video (formerly Video AI) is the most widely used consumer/prosumer AI tool for restoring VHS, Hi8, MiniDV and DVD-sourced home video. This is the vendor's own recipe for interlaced SD.

## Steps (as documented)
1. **Model:** pick a Dione model matching the source - *Dione DV* for DV/MiniDV-type interlaced footage (Dione TV for broadcast/VHS-type). Dione deinterlaces and upscales in one pass.
2. **Output resolution:** set in the output menu; the example doubles 720x480 to **1440x960** (choosing a resolution locks the enhancement filter).
3. **Video type: Interlaced.** Field order can be set manually (NTSC DV is usually bottom-field-first, most analogue captures top-field-first) or left on Auto.
4. **Frame rate:** with Interlaced + Dione the output is **doubled** (59.94p / 50p) - each field becomes a frame, preserving smooth home-video motion. Change it in the output menu if you need 29.97/25.
5. **Preview and inspect** at 100 % zoom before committing to a long render.

## Community/related guidance (from search results)
- Aim for 2x / 1080p from SD; forcing 4K from VHS doesn't add real detail.
- For badly degraded tape, follow with an enhancement model (Proteus with moderate noise reduction and compression-revert, modest detail recovery) or the slow generative *Starlight* model.
- Some users deinterlace first with QTGMC (lossless FFV1 intermediate, correct field order) then upscale; one community comparison found Topaz's single interlaced pass gave sharper results - **test both on a short clip of your own tape**.
- Output to an intermediate codec (ProRes) for editing; keep the original capture untouched.
