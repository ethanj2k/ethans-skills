# Multicam Tips & Tricks for Premiere Pro Editors

- **Author / publisher:** Jarle Leirpoll, PremierePro.net
- **Date:** 23 February 2021 (last modified September 2026)
- **Source URL:** https://premierepro.net/multicam/
- **Type:** Advanced technical tutorial
- **Related:** "Syncing Dual System Audio in Premiere Pro", https://premierepro.net/audio-syncing/

## Why it's well regarded
Leirpoll wrote the multicam chapter of Adobe's official *Premiere Pro Best Practices and Workflow Guide* and the roughly 1,200-page book *The Cool Stuff in Premiere Pro*. This is the definitive deep dive on Premiere multicam. It's essential for a 2 to 4 camera ceremony plus lav and soundboard audio.

## Techniques most relevant to wedding ceremonies and speeches

### Audio routing that doesn't bite you
- When building multicams manually, set the master to **Multichannel** (even with only 2 channels), not Stereo. A Multichannel master can be expanded later, but a Stereo one can't.
- **Shift+G on source clips** (Modify Audio Channels) lets you set them to **mono** and choose which tracks to keep *before* they go into a sequence.
- Build a **"Direct Out" sequence preset**: Multichannel master, mono tracks, each track routed to its own output (A1 to ch 1 panned left, A2 to ch 1-2 panned right, A3 to ch 3, and so on). Save it as something like "1920x1080 23.976 DIRECT OUT". Then every lav, recorder and camera mic stays independently mixable.
- Since **v24.1, multicams nest by default**, so a sequence made from a multicam gets normal audio tracks. "Multi-Camera Follows Nest Setting" in the Timeline menu ties the behaviour to the "Nest-or-Not" button.

### Syncing
- **Clip > Synchronize** by audio, timecode, in/out points or markers.
- Timecode sync leaves the clip with the **lowest start timecode** in place. Waveform sync **never moves clips left**, so put the clip that needs to move to the left first.
- Only one clip per track can be synced at a time. To batch sync, put each clip on its own track, sync, then move them back.
- **Manual sync for stubborn clips (church echo):**
  - **Marker method:** park the playhead on a distinct event, press **M** on the same moment in the Source Monitor, then snap the marker to the playhead.
  - **Audio check:** solo both tracks and nudge with Alt/Cmd plus arrows (add Shift for bigger steps). **An echo means misaligned.** Enable *Show Audio Time Units* for single-sample nudges.
  - **Video check:** lower opacity on the upper clip and compare.

### Video-only multicam (keep your mixed audio)
- Option/Alt-click to select only the video, **Nest**, then **Multi-Camera > Enable**. Now you cut angles while the separately mixed lav and soundboard audio stays untouched underneath. This is ideal for vows and speeches.

### Mixed HD and 4K cameras
- The first clip selected sets the multicam's size. In an HD multicam, apply **Set to Frame Size** to 4K clips *inside* it. Flatten after editing to get the full 4K back for reframing.
- **Fake a second angle:** duplicate a 4K layer inside the multicam and scale one copy into a close-up. That turns a single locked-off ceremony cam into wide plus tight.

### Practical tips
- Cameras that **stop and start**: paste that camera's clips, disabled, above the multicam so you can see when it was rolling.
- **Playback stutter:** close the multicam in the Source Monitor while cutting.
- Grade per camera by nesting each camera track inside the multicam.
- There's no "practice mode", so drag a fresh copy of the multicam into the timeline to redo a pass.
- Trim shortcuts: **Q / W** (ripple trim start or end to playhead), **Shift+Q / Shift+W**, **E** (extend edit), Cmd/Ctrl+K (split).
- Transcription reads track 1 by default, so keep the transcribed source on the lowest track.
