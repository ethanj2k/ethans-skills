# DaVinci Resolve Studio: Voice Isolation

- **Publisher:** Blackmagic Design; tutorials from PodcastVideos.com and DaVinci Resolve Club
- **Sources:**
  - PodcastVideos.com, "How to Use the Blackmagic DaVinci Resolve Voice Isolation Processing Tool" (Jul 2026): https://www.podcastvideos.com/how-to-use-the-blackmagic-davinci-resolve-voice-isolation-processing-tool/ (fetched)
  - DaVinci Resolve Club, "DaVinci Resolve Inspector: Core Controls Explained": https://davinciresolveclub.com/davinci-resolve-inspector/ (confirmed by search)
- **Type:** Independent tutorial
- **Cost:** Studio only
- **Why it's well regarded:** A neural model separates speech from HVAC hum, traffic and crowd noise without any manual spectral repair. It works per clip or per track and runs in real time on modern GPUs.

## Workflow
1. Select the clip on the timeline.
2. Open the **Inspector > Audio** tab. Clip-mode controls are Volume, Pan, Pitch, a six-band EQ, Dialogue Leveler and (in Studio) **Voice Isolation**.
3. Switch Voice Isolation on and set the amount.
4. To process a whole track instead of one clip, apply it at track level in Fairlight or the track controls.

## Settings and tips
- At 100% it can remove noise entirely, but it may add a metallic ring and digital speech artefacts.
- PodcastVideos recommends **70 to 85%** to keep some room character.
- Start at maximum and lower it until the artefacts go away.
- Pair it with **Dialogue Leveler** to even out loud and quiet speakers. Resolve 20's Cut-page voiceover palette exposes both as quick tools.

## Limitations
- The amount needed depends on the source, so there is no single right setting.
- It is a speech tool. Don't put it on music or ambient beds.

## Applying it to travel, family and wedding footage
- **Travel:** pieces to camera on busy streets or near waterfalls. Try 70% so the place still sounds like a place, and keep a separate ambience track for atmosphere.
- **Family:** party recordings with kids shouting in the background. Isolate the speech for the toast or song, then crossfade back to the full mix for atmosphere.
- **Weddings:** reception speeches recorded through a venue PA with crowd chatter. Isolate the speaker's lav or recorder and blend in a little room mic for laughter and applause. Compare against Premiere Enhance Speech or Descript Studio Sound if the voice sounds metallic.
