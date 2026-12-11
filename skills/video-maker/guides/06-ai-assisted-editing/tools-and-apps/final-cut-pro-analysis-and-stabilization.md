# Final Cut Pro (Mac): Media Analysis (Find People, Balance Color, Visual Search) and Stabilization / Rolling Shutter

- **Publisher:** Apple (Final Cut Pro User Guide); plus Larry Jordan and an Apple Community thread
- **Sources:**
  - Apple, "Video analysis options in Final Cut Pro for Mac": https://support.apple.com/guide/final-cut-pro/video-analysis-options-verb6acc101/mac (fetched)
  - Apple, "Correct shaky video in Final Cut Pro for Mac": https://support.apple.com/guide/final-cut-pro/correct-shaky-video-verbacf92b/mac (fetched)
  - Apple Community, "What version of final cut pro analyzed for excessive shake": https://discussions.apple.com/thread/255596077 (confirmed by search)
  - Larry Jordan, "Stabilize Shaky Video Footage Using Apple Final Cut Pro": https://larryjordan.com/articles/stabilize-shaky-video-footage-using-apple-final-cut-pro/ (confirmed by search)
- **Type:** Official documentation
- **Cost:** Final Cut Pro is US$299.99 one-time on Mac, or part of the Apple Creator Studio subscription.
- **Why it's well regarded:** Analysis at import tags clips automatically with keywords and Smart Collections. The InertiaCam and SmoothCam stabilisers are fast and look natural.

## Analysis options (at import, or later on browser clips)
Results appear as analysis keywords on clips or clip ranges.
- **Balance color:** checks colour balance and contrast and auto-corrects once the clip is in the timeline. You can toggle the correction.
- **Find people:** counts people and detects shot type in video and stills. It adds the keywords **One Person, Two Persons, Group, Close Up Shot, Medium Shot, Wide Shot**.
- **Consolidate find people results:** reduces this to one people keyword and one shot-type keyword per 2-minute segment, keeping the widest shot and the largest group.
- **Create Smart Collections after analysis:** makes a Smart Collection per people keyword in a "People" folder inside the event.
- **Visual Search** (FCP 12+): analyses clips for objects and actions so you can search by description. See `final-cut-pro-12-search-and-beat-detection.md`.
- **Remove pulldown:** for tape sources only.
- Dragging files straight from Finder skips the options window and uses the defaults set in **Settings > Import**.

### What happened to "Excessive Shake"
Older FCP X versions (10.0.x) had an "analyze for stabilization" option that tagged **Excessive Shake** ranges. According to the Apple Community thread, by 10.5.1 you could still filter by that keyword but no longer generate it from Analyze and Fix. Apple's current stabilisation page still says you can find shaky sections through Excessive Shake tags in the timeline index's Tags pane, so those tags may persist from analysis done when clips are stabilised. **Practical takeaway:** don't rely on FCP alone for automatic shake triage on new footage. Use Spingle or Selects (which flag shaky and blurry shots) or a DIY analysis pipeline.

## Stabilization and Rolling Shutter workflow
1. Select the timeline clip and open the Inspector (Cmd-4), **Video** tab.
2. Tick **Stabilization** (the box turns blue and analysis runs) and/or **Rolling Shutter**.
3. **Method:**
   - **Automatic** (default) picks between the other two.
   - **InertiaCam** suits footage with intentional pans and zooms. It has a **Smoothing** slider, and when the analysis supports it, a **Tripod Mode** checkbox that simulates a locked-off camera.
   - **SmoothCam** has three sliders: **Translation Smooth** (X/Y), **Rotation Smooth** and **Scale Smooth** (Z, push in or out). Zero disables an axis, and higher values compensate more.
4. Play back to check.

## Tips
- Corrections apply to whole clips, not ranges. **Blade** the shaky section out first for better and faster results.
- Black edges on heavy motion: lower the smooth values, cut the worst part, or crop.
- Rolling Shutter fixes CMOS skew and wobble from fast pans. Turn it on for phone and drone footage with whip pans.

## Applying it to travel, family and wedding footage
- **Travel:** Find people plus Smart Collections lets you separate "landscape/no people" B-roll from "Wide Shot + Group" companion shots in seconds. Stabilise handheld walks with InertiaCam at moderate Smoothing. Try Tripod Mode on handheld "static" landmark shots.
- **Family:** Close Up + One Person quickly surfaces kid close-ups. Balance Color helps mixed phone footage look consistent.
- **Weddings:** use Tripod Mode for handheld detail shots (rings, invitation). SmoothCam with Rotation Smooth helps tilted handheld dance-floor shots. Check faces for wobble.
