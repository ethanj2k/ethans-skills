# House rules for family films

These rules come from real feedback on a series of family films (travel films, a wedding, home videos) made with this pipeline. They sit on top of [`MASTER-GUIDE-for-editing-agents.md`](MASTER-GUIDE-for-editing-agents.md), and where the two disagree, these win. They are defaults: anything the user tells you about their own preferences wins over both. The tooling, the pipeline and the machine pitfalls are in the `video-maker` skill, not here.

## What made a film "much better"
The earlier films were "okay/good but not great", because of choppy cuts, the music dipping when nobody talked, and a lack of smoothness and cinema. What fixed it:
- **Plan structure first** (master guide §3–§4). A chapter per song, sequences per place, and a thread with a payoff (for example a question asked on the way there, answered on arrival).
- **Cut only after camera moves settle** (§5.2–§5.3). Measure the moves, don't guess them. Moving-to-moving cuts only when the direction matches.
- **Cut on bars**, and change chapters on section changes (§6.3).
- **Songs play whole, one per chapter.** Never cut bars out of the middle of a song: blind music edits made the song "cop it". If the footage runs out, the song may fade out at one of its section boundaries over 2.5–3 s.
- **Music at one steady level.** It ducks about 9 dB only under spoken words, with short ramps. Never fade it for quiet stretches, and no music-free scenes.
- **Continuous natural sound** under the music, crossfaded across cuts (§8.1).

## Length
- **Length doesn't matter.** The clean footage and the whole songs set it. Never pad with weak shots to hit a target. Lengthen the strongest human moments instead, or end a song early at a section boundary.

## Picture
- **Slow motion on landscapes only:** scenery, sea, sky, drone-style views. Never on people, kids or action, and never while anyone talks. At most about one per chapter.
- **Never use the first 2 s or the last 1 s of a clip.** The operator is still settling or reaching for the button.
- **No camera resets**, where the camera pans one way and then swings back to restart. No whip pans, focus or zoom hunts, or lens-blocked frames.
- **No jolts inside a shot.** Event and family camera operators reframe while still recording: the picture sits still, shoves sideways, then settles or starts a new pan. The family reads this as "random jolts" even when every cut is clean. Check the whole used range of every shot, not just its ends, frame by frame (`jolts.py` in the pipeline). Slide the in/out, cut the jolt out, or cover it with another camera or a real cutaway. Stabilisation does not hide a reposition.
- **No jump cuts.** Don't cut from a clip back to itself at the same framing. The same clip twice in a row needs a shot-size change and at least about 10 s of time skipped.
- **Trim to the moment.** Don't dwell on one activity: a process gets a few beats (3–4 shots, about 10–15 s), not a whole sequence.
- **No still photos or freeze frames** unless the user asks for them.
- **Titles sparingly:** the film title, and at most a small place title at each new place.
- **Phone footage** (portrait) only where it carries a moment the camera missed. Crop it to a 16:9 band that holds the subject, or leave it out.
- **Colour natural:** gentle per-shot exposure balance and matched cameras, no creative look.

## Talking
- **Keep only talk that pays off:** sweet, funny, or telling the story (the thread lines, a recap told at dinner). Cut camera-direction lines ("look at the camera", "say hi to the camera") and set-up chatter.
- **Narration:** a recap filmed later in the trip can run as voice-over across the earlier footage, about 60–70 s per chapter at most.
- **Names:** write people's names the way the family spells them (ask), and a nickname only when quoting speech that says it. Check every name against the transcript's mishearings.

## Weddings and multicam (from the wedding film)
- **Real reactions only.** A reaction cutaway must come from the same moment (a synced second camera) or be clearly generic. Check that no reaction frame shows the person who is speaking sitting in the audience.
- **Motivate every angle change** at a sentence or speaker boundary. Alternating cameras on a timer reads as random.
- **Hold framings for a paragraph:** at least 20–30 s on speeches and 8–10 s while people talk. Cover trims with a real cutaway or another camera.
- **Speeches and vows stay word for word.** Cut countdowns, waiting and repeat takes around them.

## Delivery
- **Deliver the 4K master only** by default. No 1080p, no interim or preview versions unless asked.
- **Subtitles as a separate `.srt`** with the same name as the film, never burned in or embedded.
- **Commercial songs are fine for private viewing.** Before anything goes on YouTube (even unlisted), warn the user about Content ID and offer a cut with licensed music.
