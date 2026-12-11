# Working notes: why automated edits feel random/choppy (for MASTER-GUIDE synthesis)

## Root causes (sourced)
- Arbitrary/random shot lengths -> no established average shot length -> no rhythm, reads as jitter. (Palomar editing notes; Pinnacle rules of thumb)
- Cutting mid camera-move: pans/tilts need a settle. MAGIX: hold 2-4 s on start frame and 2-4 s on end frame; don't stop mid-pan. Exception: whip pans hide cuts. (magix.com/us/video-editor/film-techniques/)
- Chaining moving shots: Pinnacle — separate pans/zooms with static shots. https://help.pinnaclesys.com/pinnacle/v23/en/help/pinnacle-studio/h2-rules-of-thumb-for-video-editing.html
- Motion-direction clashes: PremiumBeat (Noam Kroll) — L/R pan into tilt-up is jarring; cut pan->same-direction pan; 1-2 frames make or break it; contrast shot sizes (wide->close), never cut between near-identical angles. https://www.premiumbeat.com/blog/44840/
- 30-degree rule / jump cuts between similar framings. https://en.wikipedia.org/wiki/30-degree_rule
- Cut on (subject) action in the first third of the movement, next shot continues it. https://www.videomaker.com/article/c10/13536-cutting-on-action/
- Pinnacle counter-intuitive rule: less motion in shot -> shorter; fast motion & wide shots -> longer.
- Chronology errors (day->night->day) are flagged as pacing failure score 1 by VlogReward. https://arxiv.org/html/2607.22632v1
- Clips "miss the key moment" — start too early / run too long (VlogReward Cinematography & Clip Selection).
- Pro editors on AI ads (arXiv 2608.24329): off-theme filler shots, non-chronological ordering, music cut off abruptly, hard cut to black end card, missing sound bridges (L/J cuts, swooshes, foley), flat music energy without crescendo, eye-trace breaks between consecutive close-ups, subjects near frame edges, low-contrast captions. https://arxiv.org/html/2608.24329v1
  - Cinematic ads: 1.2 s avg shot (range 0.5-7.5), cut on action 52%, montage 37%, cut to beat 22%, movement match cut 18%.
- CutClaw (music-synced agentic editor): PySceneDetect @2fps, VLM shot captions, Whisper; music -> candidate cut grid from downbeats + pitch change + spectral energy shifts, dedup peaks, group into sections; each scene used once; clip duration == music interval; reviewer rejects dark/shaky/broken clips, checks protagonist presence & no reused footage; aligned if cut within 0.1 s of onset. Baselines without AV sync + semantics give "repetitive outputs devoid of narrative progression". https://www.emergentmind.com/papers/2603.29664
- Cutback: cut on action/intention, cut on last consonant, normalise audio, avoid abrupt hard cuts between very different topics. https://cutback.video/blog/why-your-video-edits-feel-choppy-how-ai-rough-cuts-fix-pacing-and-flow

## Music
- Cut on downbeats (beat 1), occasional beat 3; not every beat. Big changes on 4/8-bar phrase & section changes; rank musical events and reserve biggest visual changes for biggest musical changes; don't make every clip identical length. Travel: let landscapes breathe, cut on phrase changes. Rising pitch -> upward motion. End music on a phrase-ending downbeat. (cutagent.ai, beat2cut, nofilmschool Larry Jordan, storyblocks)

## Shot-length benchmarks
- Modern films ASL ~4-6 s; There Will Be Blood 13.3 s; cinematic social ads 1.2 s; travel cinematic: ~2-5 s average, sub-second only at peaks.

## Structure
- Sequence shooting/5-shot: wide (where), medium (who), close (emotion), detail (what), creative/POV. Build each location as a mini sequence, not random shots. (adorama, Columbia TC handout)
