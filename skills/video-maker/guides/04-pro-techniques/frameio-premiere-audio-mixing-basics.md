# The Editor's Guide to Audio Mixing in Premiere Pro

- **Author / publisher:** Chris Salters, Frame.io Insider (Aug 2021)
- **Source:** https://blog.frame.io/2021/08/16/premiere-pro-audio-mixing-basics/
- **Type:** Article / step-by-step mixing workflow
- **Why it's well regarded:** Written by a working editor for editors who must deliver a decent mix without a sound team; gives concrete track layouts, levels and EQ/compression starting points.

## 1. Track layout
- Group by type: **dialogue on top, SFX in the middle, music at the bottom**; leave locked spacer tracks between groups.
- **One speaker per track**; if a speaker changes location (indoor/outdoor), split those clips onto separate tracks (voice tone + room tone differ).
- Separate tracks for production effects (whooshes/hits/risers), foley, ambiences, and nat sound.
- Checkerboard music cues across two tracks (easier crossfades and cue sheets).

## 2. Clean-up first
- Solo dialogue; listen for clipped word heads/tails; fix with trims and **short fades**.
- VO breaths: remove for a polished "voice-of-God" feel, keep for an intimate feel.

## 3. Submixes (buses)
- Window > Audio Track Mixer; add at least 3 submixes: **DIALOGUE, SFX, MUSIC**; route each track via the dropdown above its pan knob.
- Put processing on the submix once (easier and cheaper than per-clip). Copy/paste whole track-effect stacks between tracks/sequences.

## 4. Metering
- Peak meters: never let the mix exceed **-6 dBFS** (some vets say **-10**). Numbers are guides; trust ears.
- **Loudness Radar** on the master: target **-24 LKFS broadcast** or **-16 LKFS online**; set radar speed to roughly sequence length; anything yellow is too loud.

## 5. Mixing order and starting settings
- **Music first (soloed):** Parametric EQ on the music bus, "scoop" the mids (cut ~mid band, gentle boost lows/highs) so dialogue cuts through. Underscore level around **-22 to -18 dB**. Duck under speech.
- **Dialogue:** DeNoise (defaults usually fine); Parametric EQ "Vocal Enhancer" preset (**high-pass ~100 Hz**, gentle dip **~300 Hz** for mud, gentle lift **4 kHz+** for presence); Multiband Compressor "Broadcast" preset then lower makeup gain. Dialogue peaks around **-15 to -12 dB**.
- **SFX last, not soloed**, so they sit in the full mix.
- **Final pass:** run Loudness Radar over the whole sequence; adjust to hit or sit under target.

## 6. When to hire a pro
A truly professional mix belongs in a DAW with an audio pro; a clean pre-mix gives them a head start.
