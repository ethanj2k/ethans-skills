# 5 Ways to Manipulate Time in Adobe Premiere Pro (Speed Ramps and Time Remapping)

- **Author / publisher:** Jason Boone, PremiumBeat ("The Beat")
- **Date:** 20 July 2021 (updated 17 August 2021)
- **Source URL:** https://www.premiumbeat.com/blog/manipulate-time-adobe-premiere-pro/
- **Related (confirmed via search):** "How to Use Time Remapping in Adobe Premiere Pro" (https://www.premiumbeat.com/blog/time-remapping-premiere-pro/) and "Video Tutorial: Time Remapping in Premiere Pro" (https://www.premiumbeat.com/blog/time-remapping-in-premiere-pro/)
- **Type:** Article / tutorial

## Why it's well regarded
Speed ramps are the signature move of modern travel edits (Dalessandri retimed every clip; Kolder ramps through his camera-move transitions). Jason Boone is PremiumBeat's long-time Premiere instructor, and this is a clear reference for every time tool in Premiere.

## The five tools

### 1. Rate Stretch (R)
- Press **R**, then drag a clip edge to make it faster or slower to fill a gap, for example to make a shot land exactly on the next beat marker.
- To see the speed % in clip names: timeline **wrench > Show Video Names**.

### 2. Speed/Duration (Cmd/Ctrl+R)
- Type an exact %. **Unlink speed and duration** to keep the timeline In/Out fixed.
- Options: Reverse, Maintain Audio Pitch, Ripple Edit.
- **Interpolation**: Frame Sampling (crisp, can stutter), Frame Blending (soft), **Optical Flow** (synthesises frames; good for slowing 24/30p footage but watch for artefacts around edges).

### 3. Posterize Time (effect)
- Forces a frame rate per clip: **12-18 fps** for a stop-motion or stutter look. It can also make 60p footage feel like 24p.

### 4. Interpret Footage
- Project panel > **Clip > Modify > Interpret Footage** > assume a new frame rate. Example: conform **60p or 120p clips to 24/25p** for true, smooth slow motion (2.5x/5x) with no interpolation. This is the cleanest slow-mo for travel B-roll.

### 5. Time Remapping (the speed ramp)
1. Right-click the clip > **Show Clip Keyframes > Time Remapping > Speed**. Expand the track height.
2. **Ctrl/Cmd-click** the rubber band to add speed keyframes at the start and end of the ramp.
3. Drag the band **up to speed up, down to slow down** (Shift-drag snaps in 5% steps).
4. **Pull the keyframe halves apart** to create a gradual ramp (the grey transition zone), then drag the Bezier handle for an eased S-curve.
5. Gotchas: audio isn't remapped (unlink it or mute it), and a following clip can trim the retimed clip, so leave space.

## Travel speed-ramp recipe (combining this with the Kolder and Dalessandri breakdowns)
- Shoot the move at 50/60 fps or higher, with real motion: whip pan, push-in, walking forward.
- Ramp from about 100% to 300-500% into the cut, cut at peak speed to the next shot, ramp back down to 100% or slow-mo.
- Put the cut on the beat, and add a short whoosh plus motion blur (Transform effect, uncheck "use composition shutter angle", set the angle about 180-360).
- Use sparingly. Ramps are punctuation, not paragraphs.
