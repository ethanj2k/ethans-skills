# Understanding Loudness Part 4: Creating Loudness-Compliant Mixes for Broadcast and Netflix

- **Author / publisher:** Mike Thornton, Production Expert
- **Source:** https://www.production-expert.com/production-expert-1/understanding-loudness-part-4-creating-loudness-compliant-mixes-for-broadcast-and-netflix
- **Related Netflix spec doc (moved to Netflix Studio Partner site):** "Netflix Sound Mix Specifications & Best Practices v1.6" https://partnerhelp.netflixstudios.com/hc/en-us/articles/360001794307 (now redirects to studiopartner.netflix.net)
- **Type:** Article series by a broadcast audio professional
- **Why it's well regarded:** Production Expert is a leading pro-audio/post publication; Thornton is a long-time broadcast mixer and loudness educator.

## Targets
| Spec | Integrated | Max true peak |
|---|---|---|
| **EBU R128** (Europe/UK/AU broadcasters broadly follow similar) | **-23 LUFS** | **-1 dBTP** |
| **ATSC A/85** (US, CALM Act) | **-24 LKFS** | **-2 dBTP** |
| **Netflix** | **-27 LKFS +/-2 LU, dialogue-gated** | **-2 dBTP** |
| EBU R128 short-form (<1 min, ads/promos) | -23 LUFS + **short-term max +5 LU** | -1 dBTP |

- Pass/fail usually = integrated loudness + max true peak only.
- **Practical ceiling: mix to -3 dBTP** whatever the spec - lossy codecs (AAC, MP2, MP4) can create overs above ~-3 dBTP.

## Monitoring & metering
- **Calibrate your monitoring level** - then your ears will land you near target.
- Rule of thumb: uncompressed speech peaking ~-10 dBFS reads about target on a BS.1770 meter.
- Use **relative mode** (target = 0 LU). Suggested colour zones: momentary +/-3 LU, short-term +/-2 LU, integrated +/-1 LU.
- Measurement windows: momentary 400 ms, short-term 3 s, integrated whole programme.

## Limiting & dynamics
- Always a **true-peak limiter** on the output (sample-peak limiters miss inter-sample peaks, which can be up to 6 dB higher). Set it at **-3 dBTP**.
- Use slower compressor attack so transients survive.

## Workflow
- Plan loudness as part of prep.
- Keep **short-term loudness within about +3 / -5 LU of target** - outside that, viewers reach for the remote.
- **Mix dialogue first** near target; build music/effects around it.
- Pre-measure recurring elements (titles, credits) and run them slightly lower.
- Don't "sausage mix" short-form - over-loud content is simply turned down; dynamics give impact moments more punch.

## Netflix specifics
- Dialogue-gated measurement (Dolby Dialogue Intelligence): only speech is measured, so **dialogue is the anchor**.
- Netflix chose -27 because dialogue in -24 LKFS full-programme mixes clustered around -27.
- Netflix also recommends full-mix LRA roughly 4-18 LU and dialogue LRA <= 10 LU (per Netflix spec as summarised in search results).

## Takeaways for personal/travel/event video
- Online: -14 LUFS / -1 dBTP. TV/broadcast delivery (e.g. a local TV feature): -23 LUFS (EBU) or -24 LKFS (US) with -1/-2 dBTP - check the broadcaster's sheet.
- Even for online, mix dialogue first and anchor everything to it.
