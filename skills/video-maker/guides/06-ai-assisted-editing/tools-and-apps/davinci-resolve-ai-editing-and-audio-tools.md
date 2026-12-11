# DaVinci Resolve 20/21: AI Editing and Audio Tools (IntelliScript, IntelliCut, SmartSwitch, Audio Assistant, Dialogue Matcher, Music Editor, Beat Detection, Transcription)

- **Publisher:** Blackmagic Design; release coverage from Newsshooter, CineD and Engadget
- **Sources:**
  - Newsshooter, "DaVinci Resolve 20 final release" (May 2025): https://www.newsshooter.com/2025/05/27/davinci-resolve-20-final-release/ (fetched)
  - CineD, "DaVinci Resolve 20 Released with a Handful of AI-assisted Features": https://www.cined.com/davinci-resolve-20-released-with-handful-of-ai-assisted-features/ (fetched)
  - Newsshooter, "DaVinci Resolve 21 final release" (Jun 2026): https://www.newsshooter.com/2026/06/02/davinci-resolve-21-final-release/ (fetched)
  - Engadget, "DaVinci Resolve 20's latest AI feature can create an entire timeline based on a script": https://www.engadget.com/apps/davinci-resolve-20s-latest-ai-feature-can-create-an-entire-timeline-based-on-a-script-120009351.html (confirmed by search)
  - Blackmagic press release (Apr 2025): https://www.blackmagicdesign.com/media/partial/release/20250404-02 (confirmed by search)
- **Type:** Official release notes and press coverage
- **Cost:** Most Neural Engine AI tools need Resolve Studio (US$295 one-time). Third-party sources disagree on exactly which tools work in the free version, so check Blackmagic's comparison chart for the specific tool you need.
- **Why it's well regarded:** It is the broadest built-in AI toolset of any NLE, runs locally, and has no subscription.

## Tool by tool
### Transcription and text-based editing
- Transcribe clips or a timeline, then edit from the transcript. Resolve 20 added more languages, export with speaker labels and timecode, and better sentence breaks. Resolve 21 made it faster, improved subtitle word timing, and lets transcription and audio classification run in the background.
- **AI Animated Subtitles:** create a subtitle track from the transcript, then drag a Fusion title template onto the track header to animate words as they are spoken.

### AI IntelliScript (Cut/Edit pages)
- Give it the project script. It matches the transcribed clips to the script and builds a timeline from the best takes, putting alternate takes on extra tracks for review.
- 20.2.2 added multicam clip support. Resolve 21 imports Final Draft or plain-text scripts.
- **For non-scripted work:** write a "paper edit" (the lines you want, in order, from the interviews or speeches) and feed that in as the script.

### AI IntelliCut (Fairlight, clip level)
- Removes silent or quiet sections.
- Checkerboards dialogue, putting each speaker on their own track.
- Creates ADR cues from speaker information in the transcript.

### AI Multicam SmartSwitch (Edit page)
- Build a multicam clip (Resolve 20 can also sync on a reference audio track), then click **SmartSwitch** in the multicam viewer. It cuts to the active speaker using both audio and lip movement.

### AI Audio Assistant (Fairlight)
- Takes an unbalanced timeline and produces a finished mix in one click. It organises tracks, evens out dialogue, sets music and effects relative to dialogue, and masters the result.

### AI Dialogue Matcher
- Matches one clip's dialogue tone, level and room sound to another. Use it when the same person was recorded on different devices or days.

### AI Music Editor / Music Extender
- Lengthens or shortens a music clip to a target duration and offers four versions with visible edit points. You can also break the song into sections.

### AI Detect Music Beats
- Analyses music and drops markers on the beats. Clips can snap to the nearest beat with frame accuracy, which is the basis for beat-synced montages.

### Other Neural Engine tools relevant to this guide
- **Magic Mask v2:** one mode, point selection plus a paint brush, and better tracking through obstructions and low-quality clips. Resolve 21 can render it in place as an external matte.
- **Speed Warp:** AI frame interpolation for slow motion. Smooth Cut now uses Speed Warp to hide jump cuts. Resolve 21 made the Metal version on macOS up to 2x faster.
- **SuperScale:** 3x and 4x AI upscaling for archival or phone footage.
- **Motion Deblur, UltraSharpen, UltraNR** (Resolve 21): rescue footage that is soft or blurred from motion. Motion Deblur renders new media and keeps the originals. Severe blur may not be recoverable.
- **CineFocus** (Resolve 21): synthetic depth of field and rack focus. It cannot recover depth the camera never recorded, so check hair and foliage.
- **Voice Isolation:** see `davinci-resolve-voice-isolation.md`.
- **AI Set Extender, Depth Map v2, VoiceConvert, Speech Generator:** generative and voice tools. Use them with consent when real people are involved.

## Limitations
- Coverage of each tool is mostly vendor-sourced. Independent hands-on testing so far has focused on IntelliSearch.
- Heavy GPU requirements. Blackmagic recommends 16 GB VRAM for demanding AI functions.
- Audio Assistant and SmartSwitch give you a starting point, not final taste.

## Applying it to travel, family and wedding footage
- **Travel:** use AI Detect Music Beats on your track, then lay B-roll to the markers. Music Editor trims the song to the film's length. IntelliCut strips the dead air from vlog pieces to camera.
- **Family:** Dialogue Matcher evens out interviews recorded on different phones over different years. Audio Assistant gives a quick balanced mix for a birthday montage.
- **Weddings:** SmartSwitch gives a first-pass cut of a two- or three-camera ceremony (officiant, couple, wide). Check the cuts at emotional beats, because the AI follows whoever is talking, which is not always the shot you want: a reaction from the bride while the groom speaks may be better. IntelliScript with a "paper edit" of speech lines builds the audio spine of a highlight film. Beat markers plus Speed Warp slow motion suit dance and confetti moments.
