# lordsmurf's VHS Capture Workflow (digitalFAQ forum)

- **Author / publisher:** "lordsmurf" (forum admin) and members, digitalFAQ.com; with corroborating VideoHelp forum discussion
- **Source URLs (existence confirmed via search; direct fetch blocked by the site's bot protection):**
  - https://www.digitalfaq.com/forum/video-capture/14716-amateur-guide-vhs.html ("My amateur guide to VHS digitization: from zero to hero")
  - https://www.digitalfaq.com/forum/video-workflows/12384-vhs-capture-workflow.html
  - https://www.digitalfaq.com/forum/video-workflows/12357-complete-workflow-lordsmurf.html
  - https://www.digitalfaq.com/forum/video-restore/2251-tbc-time-base.html (TBC explainer)
- **Type:** Enthusiast/archivist forum guidance
- **Note:** content below is drawn from search-result excerpts of these threads, not a full read.

## Why it is well regarded
digitalFAQ (and VideoHelp) are the long-standing reference communities for analogue video capture; lordsmurf's "VCR -> TBC -> capture card" chain is the de-facto conventional standard that most serious home-tape guides repeat.

## The conventional chain
- **Good VCR with line TBC** (typically a recommended JVC S-VHS deck) -> **frame TBC / frame sync** (Cypress, DataVideo type) -> **capture card known to capture cleanly** (older ATI All-in-Wonder / certain cards).
- "Line TBC cleans the image; frame TBC cleans the signal - you need both." Line TBC removes wiggly verticals/jitter; frame TBC prevents dropped frames and audio drift.
- Budget alternative: JVC deck + a DVD recorder (e.g. ES10/ES15) in pass-through as a line TBC + a frame TBC.
- Other members stress that **the condition of the VCR and tapes matters most**; for a small family collection a good deck alone can suffice.

## Capture settings
- Capture **lossless** - HuffYUV is preferred (fewer dropped frames); MPEG-2 only sometimes; never H.264/MP4 at capture.
- YUV 4:2:2, 720x480 (NTSC) / 720x576 (PAL), **interlaced as-is**; S-Video (Y/C) connection; tools: VirtualDub/VirtualDub2 or AmarecTV.
- Capture "flat" - no in-capture filters - so you can re-process the master later without re-playing the tape.
- Turn off VCR "digital 3R"-type noise reduction, which halos detail (from the "zero to hero" guide excerpt).

## Post-processing
- Deinterlace afterwards with **QTGMC** (AviSynth/VapourSynth); the **Hybrid** GUI is the easy way in. Avoid poor deinterlacers.
- Keep the interlaced lossless capture as the archival master; make deinterlaced H.264/H.265 viewing copies; any AI-upscaled version is a separate derivative.

## Tape handling (general consensus across guides)
- Log each tape (ID, label, date, condition). Fast-forward/rewind once before capture to even out tension - except tapes with mould or damage, which need professional cleaning first.
