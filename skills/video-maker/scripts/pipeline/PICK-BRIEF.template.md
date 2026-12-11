# {{FILM}}: shot-picking brief ({{DATE}})

<!-- Template. Copy to PICK-BRIEF.md in the version folder and replace every {{…}}. Keep the rules sections as they are
     (tighten them if the user has given you stricter house rules). Delete these comments. -->

The user approved the plan. You pick the shots for ONE chapter and write a cut list. Read this whole brief first, then:
- the video-maker skill's SKILL.md (craft rules, tools and pitfalls),
- the skill's `guides/MASTER-GUIDE-for-editing-agents.md` (§3–§6 especially: structure, sequences, cut points, pacing) and `guides/HOUSE-RULES-family-films.md` (they win over the master guide; any preferences the user gave in the plan win over both),
- your chapter's section of the footage catalog in `{{CATALOG}}` ({{CATALOG_SECTIONS}}; transcripts with word timings in `transcripts/<clip>.json`; contact sheets beside each clip's frames).

## What the user wants from this film
{{FEEDBACK_AND_GOALS}}
<!-- e.g. what they disliked about earlier films, in their words: "choppy cuts, the music would fade when nobody was
     talking, it didn't feel smooth". Turn each complaint into a rule below if it isn't covered already. -->

## The film
{{FILM_SUMMARY}}
<!-- e.g. "A private family keepsake of a trip (Apr 2025), about 14 minutes, four chapters, one song each, played
     whole (no music edits). Chronological. 4K 30 fps master." -->

**People** (names as they must be written; how transcripts mishear them; how to recognise them on screen):
{{PEOPLE}}

| Ch | Song (whole) | Chapter length | Footage | Place title |
|---|---|---|---|---|
{{CHAPTER_TABLE}}
<!-- one row per chapter: | 1 Morning | Song title (Artist) | **238.60 s** | date, clip range, the set piece | film title "{{FILM}}" | -->

Chapter boundaries are fixed: each chapter must tile its song length **exactly** (±0.02 s). {{PHOTOS_AND_PHONE_RULES}}
<!-- e.g. "No photos (video only), no phone footage." List clips that must not be used. -->

## Music facts (you can't hear the songs)
`checks/music.json` has, per song: `beats`, `bars` (estimated downbeats), `sections` (start/end/loudness) and `bar_db` (loudness per bar). Use them:
- **Chapter shape follows the song's sections:** quiet intro → establishing wides; builds → the journey; loud sections → the most motion and the best moments; outro → slower held shots.
- **Cut on bar lines (downbeats) by default.** Phrase/section boundaries get new sequences or big picture changes. Cuts within ±0.1 s of a bar are "on". Don't cut on every beat. Calm sections: fewer, longer shots.
- Never write out song lyrics anywhere (content filters stop the agent).

## Sound design (so it's never "the music fades when nobody talks")
- The song plays at a steady level the whole chapter. It ducks (~9 dB, 0.5 s ramps) **only under spoken words you keep as dialogue**. So keep dialogue moments few, short and worth it.
- Every shot's natural sound plays quietly under the music, crossfaded across cuts (the main session builds that). Mark `audio: "ambient"` for normal shots, `"dialogue"` only for kept lines, `"none"` for slow motion or noisy/ugly sound.
- {{NARRATION}}
<!-- e.g. "Chapter 3: the dinner recap (clip X, 2:42) is narration. Use 3–5 of its clearest passages totalling ≤ 70 s,
     laid as audio_source (J/L-cut voice) over the matching B-roll." Delete if there's none. -->

## Picture rules (all MUST; the validator checks them)
1. **Sequences, not single clips.** Each place/moment = 3–8 shots: wide/establishing → medium → close/face → detail, or detail → wide. Consecutive shots of the same subject differ by ≥ 1 shot size or > 30° angle.
2. **Camera moves must finish and settle.** Before you commit a shot, run `python motion_timeline.py CLIP IN OUT` (this folder). The out-point must be after `settled_from`, i.e. `ends_mid_move` false, unless the next shot moves the **same direction** (dir_out of A ≈ dir_in of B, within 45°). Never put two moving shots with different moves back to back; put a static shot between them. Don't start a shot mid-swing unless the move continues smoothly and settles.
2b. **No jolts inside a shot.** `motion_timeline.py` only judges the ends. Also run `python jolts.py CLIP IN OUT` on every shot: it must say `CLEAN`. A jolt is the operator reframing mid-take (static → sudden shove → static), a bump, or a pan that lurches or starts with a jerk; viewers read these as "random jolts". Slide the range, cut the jolt out (two pieces, the framing changed so it reads as a new angle), or cover it with another camera/real cutaway. `stab` does not fix a jolt. Before reporting, `python jolts_all.py cuts/chN.json` must end with `all clean` (or list each exception with what the strip shows).
3. **No camera resets, whips, focus hunts, lens-blocked or settling frames.** Never the first 2 s or last 1 s of a clip. Check with `python strip.py CLIP START END [STEP]` (0.5 s to scan, **0.2 s over the whole used range** before committing) and Read the PNG.
4. **Trim to the moment:** in just before the action, out just after it resolves; don't run past the peak. Typical 2–5 s for B-roll, longer for scenic wides and human moments (a laugh plays out).
5. **No reuse:** each source moment once. No back-to-back cuts from a clip to itself unless the framing changes by ≥ 1 shot size and ≥ 10 s of time is skipped (long continuous takes need this: intercut their moments with other clips/angles where you can).
6. **Slow motion only on landscapes** (unless the user says otherwise): scenery, sea, sky. Never people, kids or action, never while anyone talks. At most 1 per chapter, speed 0.5, on 59.94/60 fps clips.
7. **Shot length:** ≥ 1.5 s (wides/moving ≥ 2 s), ≤ 8 s unless a held scenic or a human moment (tag `hold`). Lengths follow the music energy (shorter in loud sections, longer in quiet); not uniform, not random.
8. **Every shot justifies itself:** no filler. If footage runs short for a chapter, lengthen the strongest held moments; never pad with weak walking shots. Tell the main session early: it may end the song at a section boundary instead.
9. **Talking only where it pays off:** sweet, funny, or tells the story. Cut camera-direction lines ("look at the camera", "say hi"), set-up chatter, muddy lines.

## Output (write only in `cuts/` and `checks/`)
`cuts/ch<N>.json`, a list of shots in film order:
```json
{"ch": 1, "ch_at": 0.0, "seq": "Morning at the beach", "role": "wide|medium|close|detail|creative",
 "clip": "C0001.MP4", "in": 61.2, "out": 66.4, "speed": 1.0,
 "audio": "dialogue|ambient|none", "line": "exact words kept (dialogue only)",
 "motion": {"dir_in": "static", "dir_out": "static", "settled_from": 63.0, "ends_mid_move": false},
 "why": "what's on screen and why these in/out points", "checked": "strip file names",
 "audio_source": {"clip": "...", "in": 0, "out": 0},
 "place_title": {"text": "Place name", "at": 1.0, "d": 4.0},
 "title": {"text": "{{FILM}}", "at": 1.0, "d": 6.0}}
```
- `ch_at` = start within the chapter; shots tile the chapter exactly (each next `ch_at` = previous + (out−in)/speed). `motion` = the summary from `motion_timeline.py` for the used range.
- Phone clips (IMG_*) also need `phone_y` (0 top … 1 bottom: the centre of the 16:9 band cut from the portrait frame; choose it on the strip's 10% lines).
- `title` only in chapter 1 (the film title, on a calm wide without talking, near the first section change). `place_title` once in each later chapter on a calm establishing shot (lower-left text). {{TITLE_NOTES}}
- `audio_source` only for J/L-cuts and narration.
- Also write `cuts/ch<N>.md`: the shot table, the sequences, what you checked, what you rejected and why, and any doubts.

Report back briefly: shot count, sequences, talking seconds, slow-motion shots, anything uncertain.
