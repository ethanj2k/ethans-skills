# Voice Isolation vs Dialogue Leveler in DaVinci Resolve

- **Author / publisher:** Jason Miller, DaVinci Resolve Club (checked against Blackmagic's DaVinci Resolve 21.1 Reference Manual)
- **Date:** Updated 1 October 2026
- **Source URL:** https://davinciresolveclub.com/voice-isolation-vs-dialogue-leveler/
- **Related (official forum, confirmed):** https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=170618
- **Type:** Technical tutorial (Fairlight audio cleanup)

## Why it's well regarded
Wedding speech audio is notoriously messy: reception noise, PA hum, speakers turning off-mic, a mic passed between people. This guide follows Blackmagic's own manual and gives a sensible processing order and starting values for Resolve's two built-in rescue tools.

## The tools
| Tool | Availability | Does | Use for |
|---|---|---|---|
| **Voice Isolation** | Studio only | AI separates voice from competing sound (crowd, HVAC, traffic, music) | Noise masking the words |
| **Dialogue Leveler** | Free and Studio | Lowers loud speech, raises soft speech, optional background reduction | Speaker turning off-mic, mismatched speakers |
| Clip gain or automation | All | Manual | Only a couple of bad words |

### Voice Isolation settings
- **Amount 0 to 100%** blends original and isolated voice (50% is roughly even).
- Blackmagic suggests starting at **70 to 80**. Raise it only until noise stops masking words. Too high sounds thin or "processed."
- Works on mono, stereo or dual-mono only.

### Dialogue Leveler settings
- **Presets:** *Allow wider dynamics* (default), *More lift for low levels*, *Lift soft whispery sources*, *Optimize moderate levels*. Some inspector builds list "Optimized for most sources" instead.
- **Reduce Loud Dialogue:** limiter-like.
- **Lift Soft Dialogue:** can also lift breaths, so turn it off per clip if breaths surge.
- **Background Reduction:** gentle. Leave it off unless you need it, and don't stack it on top of isolation.
- **Output Gain:** 0 to +6 dB (about +2 to +4 is a common start). It's not a loudness target.

## Where the controls live
- **Clip level:** select the clip, then Inspector > Audio. Use this when only some clips are bad.
- **Track level:** Fairlight Mixer > Track FX (enable it from the three-dot menu). Use this for one consistent mic or room.
- On the Edit page, unlink extra mono tracks if the controls don't appear.

## Processing order
1. Listen to the raw audio and mark problems.
2. Edit first: choose the best mic (lav, soundboard or camera) and split clips where conditions change.
3. **Match big clip-gain differences.**
4. **Voice Isolation, only where needed.** Back off if the voice loses texture.
5. **Dialogue Leveler** with a preset matched to the source.
6. EQ.
7. Light compression or automation if still needed.
8. Mix in context with room tone, music and effects.
9. Measure **LUFS and true peak** on the final bus.

**Remove noise before leveling.** Otherwise the leveler lifts the noise along with quiet speech.

## Testing and troubleshooting
- A/B against bypass **at matched loudness**, because louder sounds falsely "clearer."
- Test the noisiest line, the softest line, a loud line, and a mic or room change. Render the hardest 20 to 30 seconds and check on headphones, speakers and a phone.
- **Watery or robotic voice:** lower Amount. **Noise jumps at edits:** per-clip settings, room tone, short crossfades. **Pumping:** match gain first and use a gentler preset.
- Don't over-reduce reception background, or **laughter and applause start sounding unnatural.** At a wedding they're part of the story.
- Rule of thumb: if you notice the tool before the voice, it's doing too much.
