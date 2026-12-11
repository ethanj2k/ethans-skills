# Master Guide for AI Editing Agents: Travel, Family and Wedding Videos (and Travel TikToks)

**Audience:** an automated editing agent (and the human supervising it) that turns raw personal footage into a finished film. The agent's main tool is Tesseract OCR, alongside ffmpeg, Python and vision/LLM models.

**The problem this guide fixes:** current output looks "okay to good" but **random, choppy and not cinematic**. Section 1 diagnoses why. Sections 2–11 give the rules, numbers and commands to fix it. Section 12 is a scoring rubric the agent must pass before it delivers anything. Section 16 adds the rules for travel TikToks.

**How to use it:** read Sections 1–3 before every job. Treat every **MUST** as a hard rule the validator enforces (Section 12). Treat every **SHOULD** as a strong default to break only with a written reason in the edit log. For depth, follow the links to the source guides in this directory: `01-travel/`, `02-family-home/`, `03-wedding/`, `04-pro-techniques/`, `05-tiktok-travel/`, `06-ai-assisted-editing/`.

---

## 0. The core idea in one paragraph

Professional edits feel smooth because **every cut has a reason**. A cut lands where a camera move finishes, where a subject's action carries over, where the music changes, or where the story moves to a new place or idea. Shots are grouped into **sequences** (a place or moment told wide → medium → close → detail), sequences are ordered into a **story arc**, and **continuous sound** (ambience beds, J/L-cuts, music phrased to the picture) glues it all together. Automated edits feel random because they pick clips by score and cut by timer or beat, without these constraints. The fix is to make the agent **plan structure first, then choose cut points from motion, action and music analysis, then validate every cut against explicit rules.**

---

## 1. Diagnosis: why the current videos feel random, choppy and not cinematic

Each symptom below has a cause, a fix, and the Section with the details.

| # | Symptom the viewer feels | Root cause in automated edits | Fix |
|---|---|---|---|
| 1 | "Random" | Clips chosen by individual quality score with no **sequence or story structure**; place A → place B → place A; day → night → day. VlogReward gives chronology errors a pacing score of 1 out of 5. | §3 structure, §4 sequences |
| 2 | "Choppy" | **Cuts while the camera is still moving** (mid-pan, mid-tilt, mid-drone move), so shots never "land". | §5.2 camera-move rules |
| 3 | "Choppy" | **Two moving shots back to back with clashing directions**, e.g. a left pan into a tilt-up. | §5.3 motion continuity |
| 4 | "Jittery rhythm" | **Random or uniform shot lengths.** Random lengths never build a rhythm; identical lengths become predictable and mechanical. | §6 pacing |
| 5 | "Music-video-ish, exhausting" | **Cutting on every beat.** Pros cut on downbeats and phrase changes and save big visual changes for big musical changes. | §6.3 music |
| 6 | "Jump-y" | **Cutting between near-identical framings** (same subject, similar size or angle: the 30-degree rule), or the **same clip used twice**. | §5.4 |
| 7 | "Cheap, abrupt" | **Hard audio cuts.** Ambience switches off and on at every cut, clips pop, music ends mid-phrase, the video hard-cuts to black. | §8 sound |
| 8 | "Amateur" | **Music only**, with no natural sound; nothing bridges the cuts (no J/L-cuts, whooshes or foley). Pro editors reviewing AI edits flagged this most often. | §8 |
| 9 | "Not cinematic" | **Shaky, blurry, badly exposed shots** left in, or over-stabilised "floaty" shots. Also clips that **start too early or run past the peak moment**. | §2.4 QC, §5.1 trimming |
| 10 | "Stuttery motion" (technical) | **Variable-frame-rate phone footage**, 30p in a 24p timeline (drops 1 frame in 5), bad speed ramps, optical-flow artefacts, fast shutter with no motion blur. | §2.2 conform |
| 11 | "Inconsistent, home-video" | **No colour normalisation or matching** between phone, camera and drone; each clip looks different. | §9 colour |
| 12 | "Gimmicky" | **Flashy preset transitions** (spins, glitch, zoom) used as decoration rather than with a reason. Pros use about 90–95% straight cuts. | §7 transitions |
| 13 | "Eye has to hunt" | **The subject jumps across the frame between cuts** (broken eye trace), subjects near frame edges, or a vertical crop cuts heads off. | §5.5, §10 |

Sources for this table: Pinnacle editing rules of thumb, MAGIX film techniques, PremiumBeat (Kroll) on smoother edits, Videomaker on cutting on action, VlogReward (arXiv 2607.22632), *How Do Professional Editors Evaluate AI-Generated Cinematic Ads* (arXiv 2608.24329), CutClaw (arXiv 2603.29664), Cutback. Links are in §14.

---

## 2. Pipeline overview (what the agent does, in order)

```
0. Brief          -> decide genre, length, feeling, music, aspect ratio(s)
1. Ingest         -> checksum, metadata/GPS, conform VFR->CFR, proxies
2. Catalogue      -> shots, keyframes, captions, faces, CLIP vectors, OCR (Tesseract), transcript
3. QC / score     -> shake, blur, exposure, dead footage, audio quality, camera-motion type + direction
4. Structure      -> story arc + chapters + sequences (BEFORE choosing individual clips)
5. Music          -> beats, downbeats, phrases, sections, energy curve
6. Assemble       -> fill sequences with shots; choose in/out points with motion + action + music rules
7. Polish         -> stabilise selected shots, colour normalise/match/look, sound design, titles
8. Validate       -> run the §12 rubric automatically; fix; max 3 passes
9. Deliver        -> master + platform versions, loudness, captions
```

**Architecture rule (from LAVE, video-use, fcpxml-roughcut and CutClaw):** turn footage into **compact timestamped text and numbers**. Let the LLM choose **by shot ID** and write an **edit decision list (EDL) as JSON**. Let **deterministic code** do the frame maths, validation and rendering. Never let the LLM invent timecodes that aren't snapped to known shot boundaries. See `06-ai-assisted-editing/diy-pipelines/README.md` for the full command reference.

### 2.1 Brief (decide before touching footage)
The agent MUST write a short `brief.json` first:
```json
{
  "genre": "travel | family | wedding",
  "feeling": "one sentence: what should the viewer feel?",
  "story_one_liner": "what this film is about in one sentence",
  "target_length_s": 180,
  "structure": "chronological | thematic-chapters | journey-arc | story-order (wedding highlight)",
  "music": {"track": "...", "bpm": null, "mood": "..."},
  "aspect": ["16:9", "9:16"],
  "base_fps": 25
}
```
Defaults for lengths:
- Cinematic travel montage: **2–4 min**. Travel vlog: 5–10 min.
- Family recap or birthday: **2–5 min**, or one 4–5 min song for a yearly film. Social cut: 60–90 s.
- Wedding: teaser 30–60 s; highlight 3–8 min; feature 10–20 min.

### 2.2 Ingest and technical conform (fixes "stuttery motion")
- MUST keep originals read-only and work on copies or proxies.
- MUST detect VFR. If `r_frame_rate` and `avg_frame_rate` from `ffprobe` differ by more than about 1%, convert to CFR **at the phone's target rate** before editing:
  ```bash
  ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate,avg_frame_rate in.mov
  ffmpeg -i in.mov -fps_mode cfr -r 30 -c:v prores_ks -profile:v 3 -af aresample=async=1000:first_pts=0 -c:a pcm_s16le out_cfr.mov
  ```
  Put `-r` *after* `-i`; before it, the clip's timing is reinterpreted and it plays too short.
- MUST pick one **base frame rate** for the timeline: **25p** in PAL regions (Australia, UK, EU) or 24/30p elsewhere. Prefer the rate most of the footage was shot at.
- Rate mismatches:
  - **High frame rate into the base rate** (50/60/100/120 into 24/25): **conform to slow motion** (play every frame). Conform percentage = timeline fps ÷ capture fps, e.g. 25/50 = 50%. Only for B-roll without sync sound.
  - **30 into 24/25:** drop frames for static shots. For moving shots use frame blending or optical flow and check for warping, or use the shot as slow motion (80%).
- Turn **phone HDR** (HLG/Dolby Vision) into Rec.709 with a proper transform before mixing it with other footage.
- Old tapes: capture lossless and interlaced, deinterlace with QTGMC (50/60p), upscale **2× at most**. See `02-family-home/README.md` §8.

### 2.3 Catalogue (Tesseract plus additional tools)
Per source clip, store one row per **shot** with these fields:
- `clip, shot_id, t_in, t_out`
- `capture_time, gps, place_name`
- `caption`: a VLM description of what is seen
- `camera_motion` (static / pan-L / pan-R / tilt-up / tilt-down / push-in / pull-out / orbit / handheld-walk / drone-forward…), `subject_motion`
- `shot_size` (EWS / WS / MS / CU / ECU / detail), `faces[]`, `people_count`
- `ocr_text[]`, `has_text`
- `transcript_words[]`
- `scores{shake, blur, exposure, audio, highlight}`, `peak_moment_t`

Tools:
- **Shots:** PySceneDetect `detect-adaptive` (raw clips; `-m 1.5s`) or TransNetV2 (edited material). Long continuous phone or GoPro clips MUST also be split at **camera-motion changes**, not just hard cuts (see §2.4).
- **Captions and semantics:** local Qwen3-VL or Gemini at ~1 fps. Ask for JSON that includes `camera_motion`, `shot_size`, `quality_issues`, `highlight_score`, `peak_moment_t`. Snap returned times to shot boundaries.
- **Search:** OpenCLIP/SigLIP embeddings per shot (FAISS or sqlite-vec) plus FTS5 over captions, OCR and transcript, combined with reciprocal-rank fusion.
- **Faces:** detect, embed, cluster with DBSCAN, name the clusters once ("Mum", "Bride").
- **Transcript:** WhisperX (`--diarize`) for vows, speeches and pieces to camera; faster-whisper for bulk. Drop hallucinations: words over 3 s long, low-probability words over music, repeated runs.
- **OCR (Tesseract is primary).** It has three roles: location tagging (signs, stations, menus), recovering **camcorder date stamps** on old footage, and finding **text-free B-roll**.
  - Sample representative frames per shot, plus scene-change frames (`select='gt(scene,0.3)'`).
  - Run a **text detector first** (OpenCV DB/EAST, or PaddleOCR detection). Tesseract is weak on natural-scene text; give it padded crops.
  - Preprocess: grayscale, 3× cubic upscale, light blur, Otsu threshold, invert if light-on-dark, 10 px white border.
  - Settings: `--oem 1 --psm 7` (single line) or `--psm 8` (word), `tessdata_best`, `-l eng+<local language>`. Keep words with conf ≥ 60. Use `image_to_data` to keep bounding boxes.
  - **Dedupe** repeated readings into time ranges (fuzzy ratio ~88–90, max gap 1.5 s).
  - Cross-check place names against GPS reverse-geocodes.
  - Fallbacks: PaddleOCR or EasyOCR (non-Latin scripts, stylised text), Apple Vision, Google Cloud Vision, or a VLM for hard but important frames.
  - Full cheat sheet: `06-ai-assisted-editing/diy-pipelines/README.md` → "Tesseract + additional tools" and the `ocr-*.md` files.

### 2.4 QC and motion scoring (fixes "wobbly", "blurry", "missed moment")
Compute per shot, and per frame where needed:
- **Shake.**
  - Best: gyro data (GoPro GPMF, or the Gyroflow metadata export). Take the RMS of high-passed angular velocity.
  - Otherwise: Farneback optical flow on a 320 px proxy at 5–10 fps:
    - The global motion vector is the median flow.
    - **Intended camera motion** is that vector smoothed over about 1 s.
    - **Shake** is the residual (raw minus smoothed): its RMS divided by frame width.
  - Flag the **top ~10% of the trip's own footage** as wobbly; thresholds are relative to the trip.
- **Blur:** variance of the Laplacian on a 640 px grey frame. Blurry if below **0.5× the trip median**.
- **Exposure:** luma histogram. Flag more than 2% of pixels clipped at 255, or a crushed or very low mean.
- **Dead footage:** `freezedetect=n=0.001:d=2`, near-zero flow, or a pocket or ground shot (VLM).
- **Camera-motion type and direction:** from the smoothed global vector:
  - Sustained horizontal component: pan-L or pan-R.
  - Vertical component: tilt.
  - Divergence or zoom: push-in or pull-out.
  - Near zero: static.
  - Store a **motion timeline**: where each move **starts, accelerates, and settles**. This drives the cut points in §5.
- **Peak moment:** flow-magnitude peaks, VLM `peak_moment_t`, and audio peaks (laughter, cheering, a splash).
- **Audio:** `silencedetect=n=-35dB:d=0.5`, LUFS per shot (`ebur128`), wind and clipping detection.

**Decisions:**
- Reject a shot if blur is high **and** shake is high; stabilisation can't remove motion blur.
- Reject shots under 1 s of usable material.
- Mark shots that are moderately shaky but important as `stabilise=true` (§9.1).
- **Never reject a unique story moment** (vows, first steps, the summit) for quality alone. Stabilise it, trim it, or cover it with audio and cutaways.

---

## 3. Structure first: the story arc (fixes "random")

The agent MUST build the structure **before** selecting clips, then fill it in. An edit assembled clip-by-clip from a highlight score is the main source of "random".

### 3.1 Universal arc
1. **Hook (0–10 s; 2 s for vertical):** the strongest image or line, or a teaser of the climax. For weddings, a strong vow or speech line over a beautiful wide.
2. **Establish (setup):** where we are and who is here. Wide establishing shots, the place name (OCR or GPS), arrival.
3. **Journey or build:** sequences of experiences, with energy rising across them (and small dips to breathe).
4. **Climax:** the most kinetic, unique or emotional moment. Put it on the biggest musical moment (the drop or final chorus).
5. **Release and resolve:** a reflective, slower close (sunset, the drive home, the couple alone, the kids asleep). End on a held image and a resolving musical phrase. **Never** hard-cut to black mid-phrase; fade, or fold the title or end card into the final shot.

### 3.2 Ordering rules
- MUST keep **time and place coherent**:
  - Within a chapter, order by capture time unless it is deliberately thematic.
  - Never go day → night → day within a sequence.
  - Never bounce between locations without a transition device (title, travel shot, map, sound bridge).
- **Travel:** chapters by location or day. Use **bridge shots** (packing, train or plane window, driving, walking in) between places.
- **Family:**
  - Chronological is the default; thematic chapters (seasons, "beach", "campfire") often work better for recaps.
  - Mix big milestones with small everyday moments.
  - Keep complete moments and sentences (a laugh plays out).
- **Wedding:**
  - **Highlight and teaser: story order, not chronology.** Open on the standout moment or line.
  - Let **vows, speeches and letters narrate**, with B-roll and reactions underneath.
  - Emotional peak, usually the vows, then release into the celebration.
  - Documentary or feature cuts stay chronological and chaptered.
- **Every shot MUST justify itself** (VlogReward and the pro-editor study): no off-theme filler. If a shot is in only because it scored well, drop it.
- **No reuse:** each source moment is used once (CutClaw's disjoint allocation rule).

### 3.3 Chapter and section mapping to music
Split the music into sections (intro, verse, build, chorus or drop, breakdown, outro). Assign **one chapter or sequence per musical section** (CutClaw). Chapter changes land on section or 8-bar phrase boundaries. Calm intro → establishing; build → journey; drop → climax; outro → resolution.

---

## 4. Sequences: the unit of a cinematic edit (fixes "random" and "jump-y")

Each place or moment is a **mini-sequence of 3–8 shots**, not one isolated clip.

**The 5-shot pattern (shoot-for-the-edit / journalism):**
1. **Wide or establishing:** where.
2. **Medium:** who and what they're doing.
3. **Close-up:** a face or reaction (emotion).
4. **Detail:** hands, food, textures, signs. Good OCR candidates.
5. **Creative or POV:** drone, over-the-shoulder, low angle, through a window.

Rules:
- Order either wide → closer (orient, then intimate) or **detail → wide** (curiosity, then reveal). Pick per sequence and vary across the film.
- **Alternate shot sizes** between consecutive shots. Two consecutive shots of the same subject MUST differ by at least one shot size **or** more than 30° of angle.
- For a reveal: **face reacting → what they see → wide with the person still in it** (Kuleshov / Murch).
- A sequence SHOULD contain at least one human element (a face, hands, a companion). People make places feel lived in (Brandon Li).
- Use **reaction shots** generously; they carry emotion and hide cuts.

---

## 5. Cut-point rules (the heart of "smooth vs choppy")

The agent MUST choose each shot's in and out points with these rules, using the motion timeline from §2.4. Priority when rules conflict follows **Walter Murch's Rule of Six**: emotion 51% > story 23% > rhythm 10% > eye trace 7% > 2D screen plane 5% > 3D space 4%.

### 5.1 Trim to the moment
- In-point: just **before** the action or moment starts. Give it lead-in (a handle), not the arrival of the camera operator.
- Out-point: just **after** the moment resolves (the laugh finishes, the wave lands, the kiss ends). **Don't run past the peak** into dead time.
- Typical keep: the best **2–5 s** of a B-roll clip. Hold longer for scenic wides and human moments.

### 5.2 Camera moves MUST complete (biggest single fix for "choppy")
- **Do not cut during a camera move** (pan, tilt, push, drone move, gimbal walk) unless one of these applies:
  - (a) It's a **whip pan** with motion blur, used as a transition.
  - (b) The next shot **continues the same motion direction and speed** (§5.3).
  - (c) The cut is on a strong musical hit and the move is fast and continuous (montage peak only).
- A move's shot SHOULD include the **settle**: hold **~1–2 s (montage) to 2–4 s (scenic)** on the end frame after the move stops (MAGIX: 2–4 s on start and end frames). Out-points go after the settle, not before.
- Alternatively, start the shot partway through a move that is already in progress, but then let it finish and settle.
- **Never chain moving shots that change type or direction.** Put a static or near-static shot between them, or match them (§5.3). Pinnacle: separate pans and zooms with static shots.

### 5.3 Motion continuity between consecutive shots
For consecutive shots A → B, compute `dir_out(A)` (motion direction in A's last 0.5 s) and `dir_in(B)` (motion direction in B's first 0.5 s), as vectors from optical flow.
- **Moving → moving:** directions MUST match within ~45° (pan-R → pan-R or walk-R; push-in → push-in). Speeds SHOULD be similar. This is the core of the Sam Kolder / Dalessandri "seamless" style.
- **Moving → static:** allowed only after A settles; otherwise it feels like hitting a wall. If unavoidable, add a slight digital push-in to B (2–5% over the shot) so it isn't dead static.
- **Static → moving:** fine. The move starts after the cut, ideally on a beat.
- **Subject screen direction:** a traveller walking left-to-right SHOULD keep moving left-to-right across a sequence (180° rule), unless a shot shows the turn.
- **Cut on action** (subject movement): cut about **one-third of the way into** the action, and the next shot continues it (a jump into water, a door opening, a glass raised). Frame accuracy matters: 1–2 frames make or break it.
- **Match cuts** (shape, colour, brightness or motion matched across places) are the premium "travel" transition. Tag shots by dominant shape, colour, brightness and motion direction during cataloguing so these can be found.

### 5.4 Avoid jump cuts and repetition
- No cut between two shots of the same subject that differ by less than one shot size and less than 30°, unless it's an intentional jump-cut style (vlog talking head).
- No visually near-identical consecutive shots (CLIP cosine similarity above ~0.92 → reject the pair or separate them).
- No source footage reused.
- Don't place two shots with the **same camera move** back-to-back more than 2–3 times in a row, unless building a deliberate motion-matched run.

### 5.5 Eye trace and framing
- In fast sections, the **point of interest SHOULD land in roughly the same screen area** across a cut. Eye trace: keep the subject's centroid jump to less than about 25% of frame width, or deliberately lead the eye with motion.
- Consecutive extreme close-ups of eyes or faces MUST keep the pupil or face position consistent.
- Keep key subjects inside safe margins. Check every 9:16 reframe for cropped heads and products (§10).

### 5.6 Speech cuts
- Cut on word boundaries using WhisperX word timestamps. Pad ~50 ms before and ~80 ms after words. Remove silences of 400 ms or more and filler words **lightly**, keeping natural pauses in emotional speech.
- Cut "on the last consonant", not in the silence after it.
- Use **J/L-cuts** for nearly every speech edit (§8.2).

---

## 6. Pacing and rhythm (fixes "jittery" and "monotonous")

### 6.1 Shot-length targets
| Context | Average shot length (ASL) | Notes |
|---|---|---|
| Cinematic travel montage | **2–4 s** | Sub-second cuts only in peak bursts; scenic holds 4–8 s |
| Calm or slow travel (Kraig Adams style) | 5–15 s | Ambience-led, long holds are valid |
| Family recap | 2–5 s | Let human moments play uncut (laughs, first steps) |
| Wedding highlight | 3–6 s | Slower in ceremony; quicker at the reception |
| Wedding teaser | 2–4 s, 8–12 shots | Builds to one strong final image |
| Social or ad bursts | ~1.2 s (range 0.5–7.5) | From the pro-editor ad study; only for short vertical cuts |
| Feature films (reference) | 4–6 s | |

- **Length follows content** (Pinnacle):
  - Wide or detailed shots → longer.
  - Low-motion shots → shorter (but scenic beauty wides are the exception and get a hold).
  - Shots with a complete action → as long as the action.
- **Don't** set lengths randomly, and **don't** make them all equal. Use a deliberate pattern that follows the music's energy.
- Shape the energy: **slow open → build → peak → release**. Repeat this mini-shape within long pieces. Put a **breather** (a held wide, a timelapse, near-silence) after every intense run.
- Edit pass method: make a deliberately **tight** pass, then **add air back** on emotional beats.

### 6.2 Energy curve
Compute the music energy curve (RMS or onset strength per bar). Shot ASL per section SHOULD be inversely related to energy: high energy → shorter shots and more motion; low energy → longer holds and static or slow moves. The climax section has the **most motion and the fastest cuts**. The intro and outro have the longest holds.

### 6.3 Cutting to music (fixes "every-beat music-video" feel)
Analyse with `librosa` (beats, onset strength) and **madmom** (downbeats). Detect sections by novelty or self-similarity, or ask a VLM or LLM to label sections from the energy curve.

Rank musical events and match picture changes to their size:

| Musical event | Picture change |
|---|---|
| Section change (verse → chorus, drop) | New chapter or location, climax shot, biggest reveal, match cut or whip |
| 4/8-bar phrase start | New sequence or shot-size change |
| Downbeat (beat 1) | Normal cuts |
| Beats 2/3/4 | Occasional accent cuts (detail inserts) in high-energy parts only |
| Strong transient (snare, hit) | Action peak *inside* a shot (a splash, a jump), a speed-ramp peak |
| Pause or breakdown | Hold, near-silence, natural sound comes up |
| Final chord | Final held image; fade |

- **Cut on downbeats, not every beat.** Travel: cut on **phrase changes** in calm sections and on downbeats in energetic ones; let landscapes breathe.
- A cut counts as on-beat within ±0.1 s (CutClaw). Placing a cut **1–2 frames early** often feels more natural, because the visual registers as the beat hits.
- Put **action peaks inside shots** on strong beats: a cut 0.5 s before a splash so the splash hits the snare.
- Match motion to the music: rising phrases with upward motion (tilt-up, drone rise); falling with downward.
- **Never** end the music mid-phrase. Edit the song at phrase boundaries (bar lines) so the total length fits, using a crossfade on a downbeat, or fit the picture to the song.
- Music choice: it must match the **real mood** of the place or day; the commonest mistake is a track that's too upbeat. Prefer instrumental under speech; one song for short pieces, two at most for family films. Join tracks in compatible keys and tempos. Licensed or royalty-free music only if published.

---

## 7. Transitions

- **About 90–95% of edits MUST be straight cuts.** Smoothness comes from **matching** (motion, shape, colour, eye trace, sound), not effects.
- Every non-cut transition MUST have a reason:
  - **Dissolve (24–48 frames, 1–2 s):** time passing, a change of mood, a montage of quiet moments. Short dissolves (6–12 frames) only to soften an unavoidable jarring cut.
  - **Fade to or from black:** chapter break, ending. Fold the end card into the final shot rather than cutting to black.
  - **Whip pan:** energy, a location change. Both shots must have matching whip direction, blur, and a whoosh SFX.
  - **Foreground wipe** (a person, pole or wall passes the lens): a location change, masked.
  - **Speed ramp:** only on shots with real motion; eased curves; cut at peak speed on a beat; add motion blur and a whoosh. **Punctuation, not paragraphs:** at most a few per film.
  - **Match cut:** a thematic or location link (circle to circle, a door in Rome to a door in Paris).
- **Never** use preset spins, glitches, page curls, heart wipes, ripple dissolves or zoom-blur packs unless the brief explicitly wants a retro or comedic style. Keep one transition vocabulary throughout.
- Slow motion: conform high-frame-rate footage. Use it for **2–4 key moments** per film, mostly emotional details. Avoid optical-flow slow motion on complex motion (warping).
- Timelapses and hyperlapses: use them as chapter breaks or breathers. Stabilise hyperlapses.

---

## 8. Sound (the most-cited amateur-vs-pro difference)

### 8.1 Layers
Build tracks in this order: **Dialogue → Natural sound / ambience → SFX → Music.** Never ship music only.
- **Ambience bed per location/sequence:** continuous under the whole sequence and **crossfaded across cuts** (0.5–2 s), not chopped with each clip. This alone removes much of the "choppy" feel. Record or extract 30–60 s of clean ambience per place; if the clip audio is too short, loop or extend it from the longest clip of that place.
- **Natural sound up on key shots:** if you show a waterfall, a market or a crowd cheering, let it be heard (duck the music briefly).
- **SFX:** whoosh on whips and ramps; subtle foley on actions (a pour, a footstep, a camera shutter, a door); a riser into a drop; a hit on a reveal or title. If you notice an effect as an effect, it is too loud.
- **Murch's limit:** about **5 sound layers** at any moment. Rotate them in and out.
- **Silence and near-silence** before a big reveal or a key line is a tool. Drop the music under the most important vow line.

### 8.2 J-cuts and L-cuts
- Bring the **next scene's audio 0.5–2 s before its picture** (J-cut), or let the previous audio trail over (L-cut), on most scene and location changes and all dialogue edits.
- Wedding and family: let vows or speech lead into B-roll and trail over reactions.

### 8.3 Clean edges
- MUST put **audio fades of at least 10–30 ms on every clip edge** (no pops or clicks). Never cut to digital silence; fill with room tone or ambience.
- Dialogue: high-pass ~80–100 Hz, light denoise or voice isolation (~70–80%), and light compression. Don't scrub away laughter and applause.
- Wind: high-pass 80–120 Hz, then learned noise reduction at 40–65%.
- **Duck the music** under speech: music about 12–18 dB under dialogue, and hand-ride it to swell into pauses.

### 8.4 Loudness
- Web (YouTube, Instagram, family sharing): **−14 LUFS integrated, −1 dBTP true peak** (−14 to −16 for speech-led). Two-pass `loudnorm`:
  ```bash
  ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
  ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true out.wav
  ```
- Broadcast: EBU R128 −23 LUFS. Full table: `04-pro-techniques/README.md` §8.

---

## 9. Picture polish

### 9.1 Stabilisation
- Stabilise **only selected, moderately shaky shots**, trimmed to their used range.
- With gyro data: **Gyroflow** (smoothness ~0.5, dynamic zoom).
- Without: **vid.stab two-pass**, **set explicitly** because ffmpeg's defaults differ from the README:
  ```bash
  ffmpeg -ss IN -to OUT -i clip.mp4 -vf vidstabdetect=shakiness=8:accuracy=15:mincontrast=0.2:result=s.trf -f null -
  ffmpeg -ss IN -to OUT -i clip.mp4 -vf "vidstabtransform=input=s.trf:smoothing=20:optzoom=1:interpol=bicubic,unsharp=5:5:0.8:3:3:0.4" -c:v libx264 -crf 16 seg.mp4
  ```
- **Gentle is cinematic.** Over-stabilised footage "floats" and warps, while some natural handheld motion reads as intimate.
  - Lower the smoothing if edges warp or the crop exceeds ~10–15%.
  - Use a tripod-style lock (smoothing very high, or Resolve "camera lock") for meant-to-be-static handheld shots.
  - Watch for jello and rolling-shutter warping on phone footage, and turn on rolling-shutter correction when using an NLE.
- Do **not** stabilise intentionally kinetic shots (running POV, whip pans).

### 9.2 Colour (consistency is what reads as "pro")
Order (every source agrees): **1 normalise → 2 balance → 3 match → 4 look.**
1. **Normalise:** convert each camera's log or HDR to Rec.709 with the *correct* transform for that profile (CST, LUT). Never put a creative LUT on raw log.
2. **Balance per shot:** exposure and white balance with scopes. Neutral greys show aligned RGB on the parade; blacks just above 0, highlights not clipped. Skin sits on the vectorscope skin-tone line.
3. **Match:** grade a hero shot per sequence, then match the rest to it (phone to camera, drone to camera). Automatic match tools are only a starting point.
4. **Look:** **one** creative look over the whole film (adjustment layer, timeline node, or one LUT at 30–80% strength), with the balanced shots underneath. Restrained and believable: avoid default teal-and-orange; keep memory colours (skin, sky, foliage) right. Optional colour arc across the film (cooler → warmer).
- A subtle shared grain helps footage from mixed sources sit together.
- Output gamma: 2.2 for web and mobile; 2.4 for broadcast. Legal-range limiter as a safety net.
- ffmpeg-only pipeline: at minimum, normalise exposure and white balance per shot (e.g. the `colorbalance`, `eq` or `lut3d` filters), then apply one shared `lut3d` look. Automated check: per-shot mean luma and chroma of the graded frames SHOULD stay within a small range inside a sequence. Flag outliers above ~1.5× the sequence's spread.

### 9.3 Titles and graphics
- Minimal: clean sans-serif, white with a soft shadow or plate, simple fades, **3–5 s** on screen, one style throughout. Location titles (from OCR or GPS) in a lower corner, inside title-safe (~10% inset).
- Captions for speech: max 42 characters per line, 2 lines, ≤20 characters per second, not straddling shot changes.
- Optional 2.35:1 or 2.39:1 letterbox for "cinematic": only if no key action is cropped. Prefer exporting at the true wide frame size for YouTube.

---

## 10. Aspect ratios and reframing
- Decide aspect ratios in the brief. Make **dedicated 9:16 and 4:5 recuts**, reframed **shot by shot** (subject tracking or Auto Reframe), never a blind centre crop.
- Reels safe zones: keep text and key subjects out of the **top 14%, bottom 35% and sides 6%**. TikTok's zones differ (a wider right-hand rail); see §16.9.
- Vertical cuts: hook within 2 s, faster ASL, and the same story spine.
- Validate every reframed shot: the face or subject bounding box is fully inside the frame.

---

## 11. Export and delivery
- Master: ProRes 422 HQ or DNxHR (10-bit) at the timeline frame rate. Encode deliverables from it.
- YouTube: H.264 High, progressive, CFR at the timeline fps, Rec.709 tagged, AAC 48 kHz, 320–384 kbps, ~16–20+ Mbps at 1080p and 45–60+ Mbps at 4K (or upload the master). Uploading 4K gets better YouTube encoding.
- Reels: 1080×1920, H.264, CFR, AAC.
- Family archive: 3-2-1 backups; FFV1 MKV for digitised tapes; keep a README of the folder structure.
- Final checks:
  - `ffprobe` the duration against the EDL.
  - `ebur128` loudness.
  - Contact sheet or filmstrip around **every cut** to catch flash frames and black frames.
  - Watch on a phone **and** a big screen.

---

## 12. Validation rubric: the agent MUST run this before delivering

Score every item automatically where possible, and log the results. **Any failed MUST item blocks delivery.** Fix and re-validate, with at most 3 passes, then report the remaining issues to the human.

### 12.1 Automated per-cut checks (from the EDL + motion timeline + audio)
| ID | Check | Pass criterion |
|---|---|---|
| C1 | No mid-move cuts | At each out-point, camera motion has settled (smoothed motion magnitude < 20% of the shot's peak) for ≥ 0.75 s, OR the next shot's `dir_in` matches `dir_out` within 45°, OR the cut is tagged `whip` |
| C1b | No jolts inside a shot | Over the whole used range (not only the out-point), measured per frame at the source frame rate: no abrupt camera-speed change (3-frame speed changing by > ~0.08% of frame width per frame within 3 frames, and > 3x the shot's median motion) and no lone 1-frame shove. Typical cause: the operator reframing while recording. A 10 fps / 1 s-smoothed motion timeline misses these. |
| C2 | Motion continuity | Moving→moving cuts: direction difference ≤ 45°, speed ratio within 0.5–2× |
| C3 | No chained mismatched moves | Never 2 consecutive moving shots with different move types unless C2 passes |
| C4 | Shot-size / angle change | Same subject consecutive → size differs ≥ 1 step or angle > 30° |
| C5 | No near-duplicates | CLIP similarity of consecutive shots < 0.92; no source frame range used twice |
| C6 | Min / max shot length | ≥ 0.8 s (≥ 1.5 s for wides and moving shots); ≤ 8 s in montage sections unless tagged `hold` |
| C7 | Rhythm sanity | Shot-length coefficient of variation within a section between 0.15 and 0.6 (not uniform, not chaotic) |
| C8 | Music alignment | ≥ 70% of cuts within ±0.1 s of a beat; **section/chapter changes on section or phrase boundaries**; ≤ 30% of cuts on non-downbeats outside peak sections |
| C9 | Chronology / place | No time reversal within a sequence; no location ping-pong (A→B→A) without a chapter break |
| C10 | Quality | No shot in the top-10% shake or below 0.5× median blur unless tagged `story-critical`; no clipped-exposure shots > 2% |
| C11 | Eye trace (fast sections) | Subject centroid jump across cut < 25% frame width, or tagged `intentional` |
| C12 | Transition budget | ≥ 90% straight cuts; every non-cut has a `reason` |

### 12.2 Automated audio checks
| ID | Check | Pass criterion |
|---|---|---|
| A1 | No pops | Every clip edge has a fade ≥ 10 ms; no sample discontinuity spikes at cuts |
| A2 | Continuous ambience | An ambience/nat-sound bed is present under ≥ 90% of non-dialogue runtime, crossfaded across cuts |
| A3 | Nat sound used | Key action shots have their natural sound audible (not music-only) |
| A4 | Music ending | Music ends on a phrase boundary or fades over ≥ 2 s; never cut mid-bar |
| A5 | Loudness | Integrated −14 ± 1 LUFS (web), true peak ≤ −1 dBTP |
| A6 | Speech intelligibility | Music ≥ 12 dB under dialogue while speech is present |

### 12.3 Structure checks (LLM-judged with the VlogReward dimensions, 1–5 each; must be ≥ 4)
1. **Story and creativity:** a clear arc (hook → establish → build → climax → resolve); not a list of nice shots.
2. **Script and visual consistency:** visuals match the narration, music mood and the brief's feeling.
3. **Concept coherence:** no off-theme filler; the people and places are consistent.
4. **Cinematography and clip selection:** strong compositions; clips capture the **peak** of the action and don't start late or run long.
5. **Narration and voiceover (if any):** fluent, fits the tone.
6. **Pacing and rhythm:** guides attention; no dragging or rushed sections; transitions serve the story; chronologically coherent.

The judge MUST be given the **EDL as text plus a contact sheet of the first, middle and last frames of every shot**, not just 1 fps samples; frame-sampling judges miss motion problems (VlogReward). The judge MUST list specific shot IDs for each deduction.

### 12.4 Final human-style viewing checklist
- [ ] Watch once without sound: does the picture flow? Any shot where the eye hunts or the camera "lands" badly?
- [ ] Listen once without picture: does the sound flow? Any pops, dropouts, or abrupt ambience changes?
- [ ] Does the opening hook in the first 5 s (2 s vertical)?
- [ ] Is there a clear climax on the biggest musical moment?
- [ ] Does it end on a held image and a resolved musical phrase?
- [ ] Any shaky, blurry or warped shot (stabilisation artefacts, AI upscaling faces)?
- [ ] Colour consistent within each sequence? Skin natural?
- [ ] Are all important people present (family: everyone; wedding: both partners, parents)?

---

## 13. EDL format the agent should produce

The LLM chooses shots and intent; code fills and validates the timing.

```json
{
  "brief": "brief.json",
  "music": {"file": "track.wav", "bpm": 92, "downbeats": [0.65, 3.26], "sections": [{"name":"intro","start":0,"end":15.2}]},
  "chapters": [
    {"name": "Arrival – Kyoto", "music_section": "intro", "sequences": [
      {"place": "Kyoto Station (OCR: 京都駅 / GPS)", "pattern": "wide>medium>detail>close",
       "shots": [
         {"shot_id": "c12_s03", "in": 4.20, "out": 9.10, "role": "establishing-wide",
          "camera_motion": "pan-R", "settled_at": 7.6, "cut_reason": "phrase start; pan settled",
          "transition": "cut", "audio": {"nat": -18, "ambience_bed": "kyoto_station_amb", "jcut_next_s": 0.8}},
         {"shot_id": "c14_s01", "in": 1.00, "out": 3.40, "role": "medium-human",
          "camera_motion": "static", "cut_reason": "downbeat", "transition": "cut"}
       ]}
    ]}
  ],
  "validation": {"pass": 1, "results": {"C1": "pass", "A2": "fail: gap at 01:12"}}
}
```

Output both a **rendered file** and an **editable timeline** (OpenTimelineIO → FCPXML or Resolve) so a human can fine-tune. See `06-ai-assisted-editing/diy-pipelines/opentimelineio.md` and `fcpxml-roughcut.md`.

---

## 14. Quick reference: top 15 fixes, in order of impact

1. **Plan the structure first** (brief → arc → chapters → sequences), then fill it with shots.
2. **Let camera moves finish and settle**; never cut mid-move unless it's a whip or a direction-matched cut. Check the middle of every shot as well: no reframing shoves, bumps or lurching pans inside the used range (C1b).
3. **Match motion direction** across moving-to-moving cuts; put static shots between mismatched moves.
4. **Build sequences** (wide / medium / close / detail / creative) per place; alternate shot sizes.
5. **Cut on downbeats and phrases**, not every beat; reserve big changes for big musical moments; never end music mid-phrase.
6. **Continuous ambience beds crossfaded across cuts**, plus J/L-cuts and natural sound. Never music only.
7. **Audio fades on every edge**; −14 LUFS / −1 dBTP.
8. **Trim to the peak**: in just before, out just after; drop off-theme filler and duplicates.
9. **Conform VFR to CFR** and use one base frame rate; conform high-frame-rate footage for slow motion.
10. **Reject or stabilise wobbly shots**, gently, using trip-relative thresholds.
11. **Normalise → balance → match → one look**, consistent across all cameras.
12. **About 95% straight cuts**; every transition motivated; speed ramps sparingly.
13. **Shot-length pattern follows the music energy curve**: deliberate, neither random nor uniform.
14. **Hook, climax on the drop, resolve on a held final image.**
15. **Run the §12 rubric**, with judges given contact sheets plus the EDL, and fix before delivering.

---

## 15. Sources and further reading

**In this directory (about 200 guides):**
- `01-travel/README.md`: Dalessandri, Sam Kolder, Brandon Li, Kraig Adams, Peter McKinnon, Musicbed, PremiumBeat, Frame.io and more, with a consolidated checklist.
- `02-family-home/README.md`: recaps, 1SE, birthday and vacation films, digitising tapes and film, archiving.
- `03-wedding/README.md`: Stillmotion, Patrick Moreau, Musicbed, Matt Johnson sound, multicam, skin tones.
- `04-pro-techniques/README.md`: Murch, eye trace, Kuleshov, J/L-cuts, colour (Cullen Kelly), audio and loudness, export specs.
- `05-tiktok-travel/README.md`: travel TikToks (Oct 2026): algorithm and search, 2026 travel formats and trends, short-form craft, specs, safe zones, music rights. Summarised in §16.
- `06-ai-assisted-editing/tools-and-apps/README.md`: Premiere, Resolve, FCP, Descript, Selects, Jumper, Topaz and others, with a capability matrix and an AI-assisted travel workflow.
- `06-ai-assisted-editing/diy-pipelines/README.md`: PySceneDetect, CLIP, Qwen-VL, Whisper, vid.stab, Gyroflow, optical-flow shake scoring, librosa and madmom, auto-editor, OTIO, **Tesseract and the OCR stack**, plus the end-to-end pipeline.
- `_research-notes-choppy-edits.md`: raw notes behind §1.

**External sources specific to this guide:**
- [Pinnacle Studio – Rules of thumb for video editing](https://help.pinnaclesys.com/pinnacle/v23/en/help/pinnacle-studio/h2-rules-of-thumb-for-video-editing.html)
- [MAGIX – Film editing techniques](https://www.magix.com/us/video-editor/film-techniques/)
- [PremiumBeat (Noam Kroll) – 3 ways to achieve smoother results in the edit room](https://www.premiumbeat.com/blog/44840/)
- [Videomaker – Cutting on action](https://www.videomaker.com/article/c10/13536-cutting-on-action/)
- [Wikipedia – 30-degree rule](https://en.wikipedia.org/wiki/30-degree_rule)
- [StudioBinder – How editors control rhythm and pacing](https://www.studiobinder.com/blog/how-does-an-editor-control-the-rhythm-of-a-film/)
- [VlogReward: Multi-dimensional evaluation for vlog editing (arXiv 2607.22632)](https://arxiv.org/html/2607.22632v1)
- [How do professional editors evaluate AI-generated cinematic video ads? (arXiv 2608.24329)](https://arxiv.org/html/2608.24329v1)
- [CutClaw: Agentic hours-long video editing via music synchronization (arXiv 2603.29664)](https://www.emergentmind.com/papers/2603.29664)
- [Cutback – Why your video edits feel choppy](https://cutback.video/blog/why-your-video-edits-feel-choppy-how-ai-rough-cuts-fix-pacing-and-flow)
- [CutAgent – Edit to the beat without cutting every beat](https://www.cutagent.ai/en/blog/davinci-resolve-edit-to-beat)
- [No Film School – Larry Jordan on montage set to music](https://nofilmschool.com/2014/09/larry-jordan-teaches-us-how-create-video-montage-set-music)
- [Adorama – Create better videos by shooting in sequences](https://www.adorama.com/alc/create-better-videos-shooting-in-sequences)
- [FFmpeg Micro – Change frame rate / VFR audio sync](https://www.ffmpeg-micro.com/blog/ffmpeg-audio-out-of-sync-isn-t-the-codec-it-s-the-frame-rate)
- [Adobe Community – iPhone VFR frame rate issues](https://community.adobe.com/t5/premiere-pro-ideas/premiere-pro-seems-to-be-taking-the-wrong-fps-from-iphone-native-camera-vfr-video-files/m-p/13403150)

---

## 16. TikTok travel videos

**Researched 7 October 2026.** This section covers short vertical travel videos posted publicly on TikTok. The depth, sources and every number below are in [`05-tiktok-travel/`](05-tiktok-travel/README.md). TikTok changes fast: re-check §16.1 and §16.3 against the newest files before each job, and re-research if they're more than about 6 months old.

**How it relates to the rest of this guide.** A TikTok is not a short family film. It has to earn every second from a stranger scrolling past. The smoothness rules still apply (§5: camera moves settle, motion matches, no jump cuts; §8.3 clean audio edges; §9 consistent colour), but structure, pacing and length work differently, as below. The [house rules](HOUSE-RULES-family-films.md) were written for long private films. Carry over the picture and talking rules (slow motion on landscapes only, never the first 2 s or last 1 s of a clip, no camera resets, keep only talk that pays off, names spelt right). Don't carry over "songs play whole" or "length doesn't matter": a TikTok uses a section of a song and is cut to a planned length.

### 16.1 What the feed rewards now (2025–2026)
- **Watch time and completion are the strongest signals**, then replays, shares and saves. Saves and shares now outweigh likes. Follower count isn't a direct factor. TikTok confirms the broad picture; the exact weights are third-party estimates.
- **The first 2–3 s decide most of it.** TikTok's own rule is to make clear what the video is by 3 s and land the hook by 6 s. A Creator Rewards view only counts after 5 s.
- **Search is now a discovery surface.** TikTok reads the caption, the on-screen text and the spoken words, and matches them to searches. Search-friendly travel videos keep earning views for weeks; most others get about 96% of their reach in the first 10 days.
- **Longer videos are favoured only when retention holds.** Creator Rewards pays only on videos over 1 minute.
- **The feed is more crowded:** views per post fell about 31% from early 2025 to early 2026 (Metricool). Several focused videos per trip beat one long highlight.
- **New travel surfaces:**
  - Local Feed (US from Feb 2026, parts of Europe from Dec 2025).
  - TikTok GO: hotel and activity booking from videos and location pages (creator tasks from 2025, booking from May 2026, US first).
  - Both reward an exact location tag and the real name of the hotel or activity.
- **The US feed was retrained** on US-only data after the January 2026 joint venture. For US audiences, compare against post-April 2026 numbers, not 2025.
- **Mood in 2026 is "real over romanticised".** TikTok's own *Next 2026* report names the "romanticise your life" montage as done and points to honest reviews, chaotic trip lore, hidden-gem detours and niche series. Cost and value content does well; "places that looked better online" is a common complaint.

### 16.2 Brief (decide before touching footage)
Write these down in the edit log:
1. **One video, one promise.** One place, one tip list, one story or one reveal. A trip becomes a **series** of 4–10 videos, not one recap.
2. **Format** from §16.3.
3. **Length band:**
   - **10–30 s** for a single reveal, a loop or a montage to a sound (best engagement).
   - **45–90 s** for a guide, story or itinerary.
   - **61 s+** only if the account is monetised and the footage genuinely holds that long.
   - The 30–60 s band underperforms in 2026 data, so don't land there by accident.
4. **The search phrase**, e.g. "Fiji with kids", "best beach in Bali for families". Check it in Creator Search Insights if possible. It goes in the on-screen text, the voice-over and the caption (§16.6).
5. **Sound plan:** a trending sound, a licensed track, a voice-over, or natural sound only (§16.7).
6. **Who and what is shown.** It's public. See §16.10 for children and privacy.

### 16.3 Format menu
Pick one. Beat sheets and examples are in the `formats-` files.

| Format | Beat sheet | Length | Status (Oct 2026) |
|---|---|---|---|
| Day trip / weekend guide | Hook "[place], X hrs from [city]" → do → eat → tip → "where next?" | 30–60 s | Trending |
| "Things I wish I knew before [place]" | Numbered tips, 3–6 s each, B-roll that *shows* each tip, strongest tip first | 30–60 s | Trending |
| Hidden gems / "N places in X" | Show the place **before** naming it → numbered reveals → save prompt | 20–45 s | Trending |
| Cost breakdown | Price card on each clip (stay, food, transport, activities) → total card | 30–60 s | Trending |
| Destination dupe / comparison | "Skip X, go to Y" → A/B or split screen → cost-difference card | 20–40 s | Trending |
| Trip lore / storytime | Hook line → voice-over story over B-roll → payoff, honest and funny | 30–90 s | Trending |
| Expectation vs reality / ironic fail | Expectation text → reality lands on the beat | 6–15 s | Trending (the Jet2 sound is dated) |
| Family travel tips | "Flying with a toddler", "what's in the kids' bag", resort-with-kids review → "save this" | 20–60 s | Evergreen, growing |
| Hotel / room tour | Reaction → reveal → 5–8 details *in use* → price per night → name and location card | 20–35 s | Evergreen, rising with TikTok GO |
| Itinerary ("48 hrs in…", Part 1/3) | Time-of-day order, place names on screen, series label | 45–90 s | Evergreen |
| Ambient / slow travel | Natural sound up, 3–5 s holds, little or no text, no music or very soft | 10–30 s | Rising (#slowtravel) |
| Recap montage to a trending sound | Meme wrapper text → beat-synced dump of best shots | 10–20 s | Evergreen; wrappers rotate monthly |
| Photo-mode carousel | Hook slide → numbered info slides, 5–10 words each | 5–10 slides | Trending for saves |
| Transition trends (outfit, teleport, airport jump) | Cover the lens or pose → cut on the drop, subject the same size both sides | 8–15 s | Saturated; needs a current sound or a twist |
| "Tell me you're in X without telling me", pure "romanticise" montages, template-only recaps | — | — | Dated; avoid |

### 16.4 Structure and hooks
- **0–2 s, the hook. MUST show the payoff or a pattern break**, never a logo, title card, black frame or slow establishing pan. Use the best view, the reveal, a reaction, or a bold claim. A **0.5 s flash of the payoff** before the hook line is a current technique.
- **Hook text:** 4–10 words, big, high contrast, on screen for at least 2 s, inside the safe zone. It must make sense **with the sound off** (over 30% watch muted). Make it provoke rather than describe: "Nobody tells you this about Fiji with kids" beats "Our Fiji trip".
- **3–10 s, deliver something real fast.** A quick payoff by about 10 s lifts retention. Then a **re-hook at about 15 s and 30 s** ("but the best part…", the next number on the list).
- **Strongest moment at 0 s or at 70–80% of the runtime**, never at 30% followed by slow explanation.
- **Ending:** no flat "link in bio" or slow fade-out.
  - Either **loop it**: the last shot matches or leads into the first shot or line, so a replay feels seamless.
  - Or end on a question or save prompt in the last 3–5 s.
  - Series: label "Part 1 of 4" on screen and post the parts on consecutive days.

### 16.5 Pacing and cuts
- **Average shot 1.5–3 s**; scenic holds 3–5 s; emotional moments or a big view 4–6 s. Vary the rhythm, never a fixed rate.
- **Something changes every 3–5 s** (new shot, punch-in, text, sound hit). On a long hold, refresh with a slow push-in or a text pop so nothing goes stale for more than about 0.5 s.
- **Cut pauses over about 0.5 s** in talking-to-camera and voice-over. Under talk, insert B-roll every 5–8 s, 1–3 s each, which also hides jump cuts.
- **Cut on the beat or 1 frame early.** Big change (reveal, new place) on the drop; normal cuts on downbeats. §6.3 still applies, just faster.
- **§5 still applies:** camera moves finish before the cut, motion directions match. Fast pacing comes from choosing short, complete moments, not from chopping moves in half.
- **Transitions:**
  - Mostly hard cuts, plus at most 1–2 in-camera transitions (hand or lens cover, whip, object wipe, match-cut on motion) where the footage was shot for them.
  - Sound design is what sells a cut: a whoosh, a riser, or a beat of silence before the reveal.
  - Dated, so avoid: CapCut packs (spins, glitch, zoom-blur) on every cut, and long intros or logo stings.

### 16.6 Text, captions and search
- **Captions on for any speech.** Use burned-in, word-by-word animated captions (1–3 words at a time), bold white sans-serif with a dark outline or box, about 48–60 px cap height on a 1080-wide frame, 42 characters per line at most. TikTok's auto-captions are a fallback, not the plan.
- **One text zone per frame.** Never stack a text overlay on top of running captions. Overlays 6 words or fewer.
- **The search phrase three times:** on screen in the first 3 s, spoken aloud, and in the first line of the post caption. Never use hidden or tiny keyword text, which TikTok treats as spam.
- **Names on screen** for every place, hotel and activity (search and TikTok GO), spelt correctly.
- **Post caption:**
  - The search phrase first, one useful line, and 3–5 hashtags (1–2 broad, the rest specific: place and niche).
  - Then the exact location tag.
  - Info formats (costs, itineraries) repeat the key facts in the caption, which is good for saves.

### 16.7 Sound and music
- **Sound on is the default experience.** Every video gets deliberate sound: music, voice-over, natural sound, or a mix. Natural sound under music still matters (§8.1), especially for the ambient formats.
- **Trending sounds:**
  - Use within 1–2 days of seeing one rise; most stay useful for about 1–3 weeks.
  - Build the edit around the sound's structure: the reveal on the drop, the place change on the cue.
  - A trending sound only counts if it's attached in the app (see the next bullet).
- **How music gets attached matters.** Music baked into an uploaded file isn't linked to the sound page, and commercial songs can be muted or blocked.
  - **Personal accounts:** add the trending or commercial sound **in the TikTok app** at posting time. If the edit relies on the beat, render a version with the music track muted and line the in-app sound up to it.
  - **Business accounts:** only the Commercial Music Library, filtered for the posting region (Australia differs from the US).
  - **Royalty-free or licensed tracks** (Epidemic, Artlist…) can be baked in; complete TikTok's music-usage confirmation if asked.
  - **Voice-over plus a trending sound:** creators add the trending sound in-app at very low volume. Some app versions now force a minimum level, so check before relying on it.
- **Voice-over:**
  - Write the hook first, then the hook → context → payoff structure. About 35–75 words for 15–30 s, 150–180 words per minute (140–150 for calm narration), sentences under 15 words.
  - Record close to the phone mic in a quiet room, peaking around -12 to -6 dB.
- **Ducking:** music down 6–12 dB under speech, 30–80 ms attack, 250–700 ms release. Duck under words only, and keep the beat drop loud. The house rule on music at one steady level, ducking only under words, still applies.
- **Loudness:** -14 LUFS integrated, -1.5 dBTP, measured after the AAC encode. TikTok publishes no target and sources disagree, so this is a safe middle.

### 16.8 Picture
- **Reframe horizontal footage shot by shot** to 9:16 (§10): track the subject, scale 175–200%.
  - **Never letterbox with black bars.**
  - A blurred-background fill (blur 40–80, 70–85% opacity) is only for the odd panorama or drone shot that can't be cropped.
  - If a reframed edit feels frantic, lengthen each cut by 0.5–1 s.
- **Prefer footage shot vertically** for TikTok-first moments. For portrait phone clips the house-rule crop doesn't apply: use them full-frame.
- **Look:** the 2026 taste is a "raw-premium hybrid": real phone-style footage, precise cutting, clean audio. Keep colour natural and matched across clips (§9.2). A gentle warm or subtle film look is fine if it's the same on every clip. Avoid orange skin, heavy teal-and-orange, maxed grain and glossy ad grades.
- **Slow motion on landscapes only** (house rule) and short: about 1–2 s in a TikTok.
- **No watermarks from other apps** (CapCut, Instagram). TikTok doesn't recommend watermarked or recycled videos.

### 16.9 Delivery spec
TikTok accepts 4K but plays back at 1080p, so upload a clean 1080p file and keep the vertical master separately if wanted.

```
Resolution  1080x1920 (9:16), square pixels
Frame rate  30 fps constant (60 for fast action); never VFR; nothing under 23 fps
Codec       H.264 High 4.2, yuv420p 8-bit, Rec.709 SDR (tone-map iPhone HDR first), MP4 +faststart
Bitrate     CRF 17, capped at 16 Mbps (30 fps) / 25 Mbps (60 fps)
Audio       AAC-LC 48 kHz stereo 256 kbps, -14 LUFS / -1.5 dBTP
Safe zones  Must-read text: x 120–900, y 240–1260
            Organic-only margins: top 108, bottom 320, left 60, right 120 (right-hand button rail)
            Captions y ≈ 1150–1350; titles y ≈ 300–700
Upload      TikTok Studio on a computer, or the app with "Allow high-quality uploads" on
```

```
ffmpeg -i master.mov -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null NUL
ffmpeg -i master.mov -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" ^
 -c:v libx264 -profile:v high -level:v 4.2 -preset slow -crf 17 -maxrate 16M -bufsize 32M -g 60 ^
 -color_primaries bt709 -color_trc bt709 -colorspace bt709 ^
 -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true,aresample=48000" ^
 -c:a aac -b:a 256k -ac 2 -movflags +faststart tiktok_1080x1920_30p.mp4
```
- **Second pass:** fill in the `measured_*` values from the first pass.
- **HDR sources:** for the tone-map chain, see `05-tiktok-travel/specs-shortsync-upload-quality-settings.md`.
- **Safe zones:** TikTok publishes no organic pixel values, so these come from third-party overlays. Check a frame against the ad-template overlay from the specs files.
- **Cover frame:** choose a frame with the place and the hook text visible.
- **Photo-mode carousels:** 1080x1920 JPEG, up to 35 images, with a hook on slide 1.

### 16.10 Before posting: public-account rules
- **Children and privacy (SHOULD):**
  - Prefer posting after leaving a place, not live.
  - Don't show school uniforms, the home address, number plates or a child's full name with identifying detail.
  - Check with the user before any child is the main subject of a public video.
  - This differs from the private family films, where all of this is fine.
- **Music rights:** commercial songs only via the in-app sound picker (personal accounts) or the Commercial Music Library (business accounts). This is the TikTok version of the house rule on Content ID warnings.
- **AI content:**
  - Realistic AI-generated or AI-altered footage must carry TikTok's AI label. That covers generated scenery, people or AI-extended shots.
  - Ordinary edits don't need it: colour, stabilisation, captions, upscaling.
  - Tools that write C2PA metadata trigger the label automatically.
- **Paid or gifted stays:** disclose with the paid-partnership toggle or "#ad" on screen.

### 16.11 TikTok validation checklist (run with §12; any failed MUST blocks delivery)
| ID | Check | Pass criterion |
|---|---|---|
| T1 | Hook (MUST) | Frame 0 is a payoff, reaction or claim. No logo, title card, black or establishing pan before 2 s. |
| T2 | Silent read (MUST) | Muted, the first 3 s tell you the place and the promise (hook text present by 0.5 s). |
| T3 | Safe zones (MUST) | All text and faces inside the safe zones on every frame. Check frames at 0 s, 2 s and every caption change against the overlay. |
| T4 | Pacing | Average shot 1.5–3 s (ambient formats exempt). No shot over 6 s without a punch-in or text refresh. No dead air over 0.5 s. |
| T5 | Smoothness (MUST) | The §12.1 per-cut checks still pass: no mid-move cuts, no jump cuts. |
| T6 | Search | Search phrase on screen in the first 3 s, spoken (if there's a voice-over), and in caption line 1. Place names spelt right. |
| T7 | Captions | All speech captioned, 42 characters or fewer per line, one text zone per frame. |
| T8 | Length | Inside the band chosen in the brief; not drifting into 30–60 s without a reason. |
| T9 | Ending | Loops cleanly, or ends with a question or save prompt. No fade to black, no dead tail. |
| T10 | Audio (MUST) | -14 ±1 LUFS, ≤ -1.5 dBTP after encode. Speech clear over music. Beat drop not ducked. |
| T11 | Spec (MUST) | 1080x1920, CFR 30/60, H.264 yuv420p, Rec.709, AAC 48 kHz; `ffprobe` checked. No watermark. |
| T12 | Rights and labels (MUST) | Music route is valid for the account type. AI label set if needed. Child-privacy check done. Paid content disclosed. |
| T13 | Phone check | Watch the export on a phone, full screen, once with sound and once muted. |
