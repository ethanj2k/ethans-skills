# Premiere Pro: Generative Extend (Firefly)

- **Publisher:** Adobe; reviewed by Videomaker and PetaPixel
- **Sources:**
  - Videomaker, "Adobe Generative Extend tool review": https://www.videomaker.com/reviews/software/adobe-generative-extend-tool-review-a-tool-poised-to-change-how-we-edit-forever/ (fetched)
  - Adobe newsroom, April 2025: https://news.adobe.com/news/2025/04/new-ai-innovation-in-industry (fetched)
  - Adobe Help, Generative Extend overview and FAQ: https://helpx.adobe.com/premiere/desktop/edit-projects/edit-with-generative-ai/generative-extend-faq.html (confirmed by search)
  - PetaPixel, "Premiere Pro's AI Generative Extend Is Surprisingly Good": https://petapixel.com/2025/02/12/premiere-pros-ai-generative-extend-is-surprisingly-good-and-actually-useful/ (confirmed by search)
- **Type:** Official feature plus independent hands-on reviews
- **Cost:** Generations were free at launch. Adobe said this was for a limited time, after which Firefly generative credits apply. One third-party summary of Adobe's rate table quotes about 125 credits per second at 1080p30 and 175 per second at 4K30. Check current terms. It needs an internet connection because generation runs in Adobe's cloud.
- **Why it's well regarded:** It solves the "this shot is 20 frames too short" problem without slow-motion hacks, and it adds Content Credentials to mark the AI-generated frames.

## Workflow
1. Select the **Generative Extend** tool in the Tools panel.
2. Drag the start or end edge of a clip outward. Premiere sends the job to Firefly, and the clip shows as generating while you keep working.
3. The new frames appear marked as AI-generated. Right-click to **regenerate** or revert. Each attempt is saved as its own file on the scratch disk, so you can compare versions.

## Limits (Adobe FAQ via search; Videomaker)
- Up to **2 seconds** of video, or up to **10 seconds** of audio only, per extension.
- One end of a clip per extension.
- Source from 360p up to 4K UHD, any aspect ratio including vertical.
- Output is generated at a maximum of 30 fps, in 8-bit SDR, even if the source is HDR, 10-bit or 60p.
- It cannot extend spoken dialogue or music. Ambient sound only.

## Test findings
- **Videomaker:** extensions were invisible at normal speed on simple shots. Frame-by-frame, fast or complex scenes showed warping, odd textures and colour shifts. In one traffic clip the cars jumbled "like a wreck just happened". It is a precision tool, not a way to rebuild a scene.
- **PetaPixel (beta):** a walking shot was nearly undetectable. A low-light tilt showed softening and the jitter typical of AI video.

## Tips
- Use it on static or slow shots: holds on landscapes, reaction shots, gentle pans and tilts.
- To stretch a camera move, trim before the move ends and extend from there.
- Extend the tail of clip A and the head of clip B to get up to 4 seconds across a cut.
- Extending ambient audio from both ends can bridge up to about 20 seconds, which is handy for masking a sudden noise in room tone.
- If you get a format error, transcode to a supported format and re-import.
- Scrub the result frame by frame for colour drift before locking, especially on graded or contrasty footage.

## Applying it to travel, family and wedding footage
- **Travel:** lengthen a sunset hold or establishing shot so it lands on a music beat. Avoid it on crowds, traffic and water with fine detail, where artefacts show.
- **Family:** extend a child's reaction shot by a second to let a moment breathe. Inspect faces closely, since uncanny faces are the most noticeable failure.
- **Weddings:** extend the end of a venue exterior or a slow aisle shot to fit the music. Extend ambient room tone under speeches to cover a cough or clatter. Be cautious about generating frames of real people at a once-in-a-lifetime event. Some couples will not want synthetic frames of themselves, so disclose it if you use it.
