# Topaz Video (AI stabilisation, motion deblur, upscaling, denoise, frame interpolation)

- **Publisher:** Topaz Labs; MASV roundup
- **Sources:**
  - Topaz Video product page: https://www.topazlabs.com/topaz-video (fetched)
  - Topaz docs, "Stabilize and Remove Motion Blur": https://docs.topazlabs.com/video-ai/how-to-guide/stabilize-and-remove-motion-blur (fetched; page is several years old)
  - MASV roundup (Mar 2026): https://masv.io/blog/best-ai-video-editor (fetched)
  - UniFab, "Topaz Video AI Stabilization: What Works and What Doesn't": https://unifab.ai/resource/topaz-video-ai-stabilization (confirmed by search; competitor)
- **Type:** Desktop app (Mac/Windows), plus plug-ins for After Effects and DaVinci Resolve, plus cloud rendering
- **Cost (fetched Oct 2026):** Personal $59/month, $39/month annual billed monthly, or $299/year. Pro $74/month annual billed monthly, or $699/year. The Personal licence restricts commercial use to organisations with revenue under $1M. Cloud credits are included and expire monthly. MASV quotes $69/month or $37/month annually.
- **Why it's well regarded:** MASV calls it the "industry-standard upscaler" and a "must-have" that can rescue soft and old footage. Its stabiliser offers a **full-frame mode that outpaints edges**, which NLE stabilisers can't.

## Models relevant to this guide
- **Stabilization:** two modes.
  - **Auto-crop:** crops in to hide edges. Topaz says this usually gives better results, but the output size changes.
  - **Full-frame:** keeps the original frame and fills the moving borders with generated pixels. It is slower, and the edges can look soft or unstable on severe shake.
  - **Strength** 0 to 100. Optional **Rolling shutter** correction and **Reduce jittery motions** (for small rapid vibrations, but it can slow processing a lot).
- **Motion Deblur (Themis model):** recovers detail smeared by fast motion. Pair it with stabilisation.
- **Upscaling and enhancement:** Proteus (general, manual controls for compression and noise), Iris (faces and broadcast), Rhea and Rhea XL (high motion), Starlight (diffusion-based; cloud on Personal, local on Pro, and not local on Mac or AMD), Nyx (denoise).
- **Frame interpolation and slow motion:** Chronos, Apollo, Aion, up to 60 or 120 fps.
- **SDR to HDR.**

## Official stabilise and deblur recipe
1. Enable **Stabilization**, choose **auto-crop**, strength **50%**. Raise it for shakier clips.
2. Enable **Motion Deblur** (Themis is the default).
3. Render a preview and inspect it zoomed in before exporting the whole clip.

## Tips
- Choose full-frame when composition matters and shake is mild. Choose auto-crop when the shake is heavy and clean edges matter more.
- Enabling both rolling-shutter and jitter correction may add processing time without helping broad shake. Test on a short preview.
- Process only the selected clips (export handles from your NLE), not whole cards. It is computationally heavy, and MASV suggests cloud credits are sometimes the better choice.
- Upscale or deblur **before** grading. Stabilise **after** trimming to the used range.

## Applying it to travel, family and wedding footage
- **Travel:** rescue handheld phone shots from a moving bus or boat (auto-crop at 50 to 70% plus Motion Deblur). Upscale drone or action-cam 2.7K to 4K to match the main camera. Make slow motion from 30p clips with Apollo or Chronos.
- **Family:** the classic use is old **VHS, DV or early-phone family videos**. Use Iris or Proteus to clean, deinterlace and upscale, then stabilise gently.
- **Weddings:** save a shaky but irreplaceable handheld moment (the kiss shot by a guest) or a slightly soft second-shooter clip. Inspect faces closely for AI artefacts before delivery.
