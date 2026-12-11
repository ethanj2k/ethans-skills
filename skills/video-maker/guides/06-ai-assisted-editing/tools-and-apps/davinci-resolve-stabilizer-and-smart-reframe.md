# DaVinci Resolve: Stabilizer (Edit/Color/Fusion) and Smart Reframe

- **Publisher:** Blackmagic Design; tutorials from DaVinci Resolve Club, Storyblocks and Simon Says
- **Sources:**
  - DaVinci Resolve Club, "Stabilize Video in DaVinci Resolve: Edit, Color & Fusion": https://davinciresolveclub.com/davinci-resolve-stabilize-video/ (fetched)
  - Storyblocks, "How to stabilize video in DaVinci Resolve": https://www.storyblocks.com/resources/tutorials/davinci-resolve-stabilize-video (confirmed by search)
  - Simon Says blog, "How to Stabilize Video Footage in DaVinci Resolve": https://www.simonsaysai.com/blog/how-to-stabilize-video-footage-in-davinci-resolve (confirmed by search)
- **Type:** Independent tutorials based on the Blackmagic manual
- **Cost:** The basic stabiliser is in the free version. Smart Reframe, Speed Warp, SuperScale and Lens Correction are Studio-only.
- **Why it's well regarded:** The stabiliser is analysis-based like Warp Stabilizer but with more control. Camera Lock gives tripod-style lock-offs, and Fusion trackers handle the hard cases.

## Before stabilising
- Set in and out points and finish any speed ramps first. Retiming or trimming afterwards means re-analysing.
- Fix strong lens distortion (GoPro, phone ultra-wide) first.
- Identify the problem: shake, subject motion, rolling-shutter jello, or motion blur. Stabilising will not fix blur and can make it more visible.
- Keep an unstabilised copy to compare against.

## Edit page workflow
1. Select one timeline clip and go to **Inspector > Video > Stabilization**.
2. **Choose the mode first.** Changing it later means clicking Stabilize again.
   - **Translation:** pan and tilt (X/Y) only. Start here.
   - **Similarity:** adds rotation and zoom. Try it if Perspective produces jello or wobble. Watch for "scale breathing".
   - **Perspective** (default): adds perspective correction, similar to Warp Stabilizer. It is not automatically the best choice. Watch for rubbery edges, bending faces and parallax pulsing in backgrounds.
   - **Camera Gyro:** only for Blackmagic camera footage with gyro data.
3. Leave **Zoom** on to hide blank edges.
4. Click **Stabilize**, then play the whole shot at normal speed, toggling the effect on and off. Judge the middle of the clip, not only the ends.

## Parameters
- **Cropping Ratio:** 1.0 means no stabilisation. Lower values mean more correction and more crop. Requires re-analysis.
- **Smooth:** lower values keep more of the original handheld feel. Requires re-analysis.
- **Strength:** scales the existing result (0 to 1). No re-analysis needed. This is the quick dial-back.
- **Camera Lock:** removes all motion. Use it for shots meant to be static, like a bumped tripod, not for deliberate pans.

## Color page and Fusion
- The Color page has the same stabiliser, mirrored from the Edit page, with a graph in the Tracker palette. Don't stack passes on both pages.
- **Fusion Tracker:** track sharp background features in both directions and set Operation to **Match Move** (Merge: BG Only). One tracking point corrects position; two or more also correct rotation and scale. Reference = Start&End smooths a deliberate move.
- **Planar Tracker Steady** is for locking a plane temporarily for paint work, not for stabilising a whole shot.

## Troubleshooting
- Warped look: lower Strength or use a simpler mode.
- Too much zoom: raise Cropping Ratio, lower Strength or Smooth, and re-analyse.
- Locks onto the wrong thing (a moving crowd, water, foliage, a passing bus): shorten the clip, simplify the mode, or move to Fusion.
- Long walking shots: split them into motion phases and stabilise each separately.

## Smart Reframe (Studio)
- In the Inspector, just below the stabiliser. It analyses a wide shot and pans it into a different aspect ratio (for example 9:16) to follow the subject. Use it alongside Resolve's vertical-timeline features for social versions.

## Applying it to travel, family and wedding footage
- **Travel:** walking city shots usually suit Translation or Similarity with a moderate Smooth so they still feel handheld. Boat and train-window shots with water or moving scenery confuse analysis, so stabilise a shorter range or use Fusion with points on fixed features. Phone footage with jello: try Similarity.
- **Family:** quick phone grabs of kids. Lower Strength so the stabilised background doesn't look like it's floating. Accept some shake, because it reads as authentic home video.
- **Weddings:** gimbal shots usually need only a light Translation pass to remove micro-jitter. Use Camera Lock on handheld "static" shots of rings or speeches. Check faces for warping, which clients notice immediately.
