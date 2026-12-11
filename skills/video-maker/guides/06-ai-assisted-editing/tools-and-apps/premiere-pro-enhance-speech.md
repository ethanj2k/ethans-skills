# Premiere Pro: Enhance Speech (Essential Sound)

- **Publisher:** Adobe; independent tutorial from Film Editing Pro
- **Sources:**
  - Film Editing Pro, "AI Dialogue Enhancement in Premiere Pro 2024": https://www.filmeditingpro.com/ai-dialogue-enhancement-in-premiere-pro-2024/ (fetched)
  - Adobe Help, "Enhance speech in Premiere": https://helpx.adobe.com/premiere-pro/using/enhance-speech.html (exists, confirmed by search; direct fetch returned 403)
- **Type:** Official docs plus an independent tutorial
- **Cost:** Included with a Creative Cloud subscription. Needs Premiere 24.3 or later.
- **Why it's well regarded:** It brings the Adobe Podcast "Enhance" model into the timeline. One click removes room tone, reverb and steady noise from dialogue. It is the quickest fix for on-camera audio recorded in bad rooms.

## Workflow
1. Put the clip in a sequence. Enhance Speech does not work on clips in the Project panel.
2. Open **Window > Essential Sound**.
3. Make sure the clip is tagged **Dialogue**. From 24.4 onward Premiere auto-tags audio type. If the Enhance option is missing, the clip is usually not tagged as Dialogue.
4. Click **Enhance**. Processing runs in the background while you keep editing.
5. Adjust the **Mix Amount** slider to blend processed and original audio. Lower it until the voice stops sounding synthetic.

## Tips
- **Light touch:** Film Editing Pro's main advice is to keep the mix as low as still gives you clarity.
- **The blend trick:** duplicate the clip onto the track below, turn Enhance off on the duplicate, drop it 10 to 15 dB, and mix by ear. This restores some natural room sound. The cost is that some of the noise comes back with it.
- On audio that was already decent, such as a lav in a quiet room, it mostly removes reverb and gives a podcast-like sound.
- At full strength it removed a loud kitchen fan in their test, but the speaker started to sound AI-generated.
- Older tutorials show a "High Tone / Low Tone" Enhance Speech. That is the previous version. Current versions use the AI model and the Mix Amount slider.

## Limitations
- It can sound "a little bit robotic" even on clean sources, and heavy processing destroys naturalness.
- It is a dialogue tool only. It will mangle music, singing or ambient sound.
- It does not replace good on-set sound or ADR.

## Applying it to travel, family and wedding footage
- **Travel:** good for wind-free but echoey pieces to camera (hotel rooms, churches, cave tours). Wind buffeting and traffic are harder, so expect artefacts. Start around 50 to 70% mix.
- **Family:** it rescues phone-recorded interviews at the kitchen table. Use the blend trick so Grandma still sounds like Grandma.
- **Weddings:** use it on vows recorded by a camera's onboard mic or a distant recorder. Keep it off the music and the room applause, and put those on separate tracks. For officiant lavs that picked up PA bleed, compare against Resolve Voice Isolation or Descript Studio Sound.
