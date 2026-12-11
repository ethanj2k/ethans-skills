# Netflix Timed-Text (Captions/Subtitles) Specs - summarised by 3Play Media

- **Author / publisher:** 3Play Media (captioning vendor), summarising the Netflix Timed Text Style Guide
- **Source:** https://www.3playmedia.com/blog/netflix-captioning-specs/
- **Related official doc (confirmed via search):** Netflix Partner Help "Timed Text Style Guide" https://partnerhelp.netflixstudios.com/hc/en-us/articles/219375728-Timed-Text-Style-Guide-Subtitle-Templates
- **Type:** Delivery specification summary
- **Why it's well regarded:** Netflix's timed-text guide is the industry's most-cited subtitle standard; its numbers are good defaults for any burned-in or sidecar captions.

## English rules
- **Max 42 characters per line**; **max 2 lines**; prefer one line unless it overflows.
- **Reading speed:** 20 characters/second (adult), 17 cps (children).
- **Duration:** min **5/6 second** (20 frames at 24 fps); max **7 seconds**.
- **Gap:** at least **2 frames** between subtitles.
- **Sync:** within 3 frames of audio; out-time may extend up to 12 frames past speech to aid reading.

## Shot-change rules
- Avoid crossing shot changes. When near a cut, either snap to the cut or keep **>= 12 frames** away:
  - Starts 8-11 frames before a cut -> move in-time to 12 frames before; starts <= 7 frames before -> move onto the cut.
  - Ends 8-11 frames after a cut -> extend to 12 frames after; ends <= 7 frames after -> pull back to the cut (keeping the 2-frame gap).

## Placement & style
- Centre-justified, bottom (move to top to avoid covering on-screen text).
- No ellipses/dashes for simple continuation; ellipsis for trailing off; hyphen for interruption.
- Sound effects/speaker IDs in lowercase [brackets]; song lyrics in italics with music notes.

## Takeaways for personal/travel/event video
- Burned-in captions for social: same principles - short lines, 2 lines max, readable duration, keep inside the platform safe zone (see Meta Reels specs), avoid flashing a caption for a few frames across a cut.
