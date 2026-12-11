# Automatically Duck Audio in Premiere Pro (Essential Sound)

- **Author / publisher:** Adobe HelpX (official documentation)
- **Date:** Current docs (living page)
- **Source URLs:**
  - https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/automatically-duck-audio.html
  - https://helpx.adobe.com/premiere-pro/using/auto-ducking.html
- **Type:** Official software documentation
- **Note:** HelpX returned 403 to direct fetch. The page's existence and steps were confirmed through search-engine indexing and corroborating tutorials (No Film School, Larry Jordan).

## Why it's well regarded
It's the official method for the single most common wedding mixing task: **music dropping under vows and speeches** and coming back up between lines. It's the fastest route to a consistent first pass.

## Steps
1. **Tag the dialogue first.** Select all vow, speech and interview clips, open the **Essential Sound** panel (Window > Workspaces > Audio, or Alt+Shift+3) and click **Dialogue**.
   - If levels vary, use **Loudness > Auto-Match** to bring dialogue to a consistent level.
2. Select the music clip(s) and tag them as **Music**.
3. Tick **Ducking**.
4. **Duck Against:** choose what triggers the duck (Dialogue, Sound Effects, Ambience, or untagged clips). For weddings this is usually Dialogue.
5. Set the parameters:
   - **Sensitivity:** the threshold at which ducking triggers.
   - **Reduce By (duck amount):** about **-12 dB** for subtle ducking, about **-18 dB** for a stronger dip.
   - **Fades:** how quickly the music dips and recovers. Use longer fades for an emotional, less "radio" feel.
6. Click **Generate Keyframes**.

## How it works
- Premiere adds an **Amplify** effect to the music and keyframes its gain, separate from the clip's volume, so you can tweak or delete the ducking without disturbing other moves.

## Wedding tips
- Treat auto-duck as a first pass. Then hand-ride keyframes so the music **swells into pauses** (after "I do", after a laugh line) and dips earlier before key words.
- Use a gentler duck under ambient or instrumental beds and a deeper one under vocal tracks.
- Tag ambience as Ambience if you want crowd beds to duck too.
