# Film pipeline template

Copy this folder's scripts into `<project>/.work/<version>/` (e.g. `v1`, `v3`). They assume that depth: by default the project folder is two levels up (`project_dir` in `project.json` overrides it), holding `music/`, `sources/` and `exports/`. Put a title font in `fonts/` beside the scripts (default `fonts/DMSerifDisplay-Italic.ttf`, free from Google Fonts; set `title_font` to use another).

**Configure first:** copy `project.example.json` to `project.json` and fill it in. Every script reads it and stops with a clear message if it's missing:

| Key | What |
|---|---|
| `film` | Film name: export, subtitle and delivery file names, mux title |
| `raw` | Footage folder (read-only; clip names in cut lists are file names in it) |
| `catalog` | The footage-catalog output for that footage (`inventory.csv`, `transcripts/`) |
| `deliver` | Where finished films are copied (no overwrite, SHA-256 checked) |
| `chapters` | `{"1": {"song": "<music file stem>", "length": <s>, "fade": <s>}, …}`: one song per chapter, played whole |
| `fix` / `sub_fix` / `drop` | Subtitle name fixes (regex), literal fixes (`""` drops a fragment), cues to drop |
| `per_shot` | Extra filters per clip, e.g. `{"C0042.MP4": {"vf_post": ["deflicker=mode=pm:size=15"]}}` |
| optional | `out`, `project_dir`, `phone_dir`, `title_font`, `label_font`, `preset`, `max_jobs`, `lock_dir`, `no_audio` |

| Step | Script | What it does |
|---|---|---|
| 1 | `music_analyze.py` | librosa: beats, estimated bars (downbeats), section boundaries, loudness per bar and where the music really ends. Writes `checks/music.json`. Run it once all the songs are in `music/`. |
| 2 | `PICK-BRIEF.template.md` | The brief for the shot-picking agents (one agent per chapter). Copy it as `PICK-BRIEF.md` and fill in the placeholders (film, people, chapter table, narration). Keep the rules sections. |
| 2 | `strip.py CLIP START END [STEP]` | Labelled frame strip (8 per row) for choosing in/out points. Phone clips are shown portrait, with lines every 10% of the height for choosing `phone_y`. |
| 2 | `motion_timeline.py CLIP IN OUT [--json]` | Camera motion every 0.25 s, from phase correlation on a 320 px proxy: pan/tilt direction, speed in %/s of frame width, `settled_from`, `ends_mid_move`, `dir_in`/`dir_out`. The pickers record its summary in each shot's `motion`. |
| 2b | `jolts.py CLIP IN OUT [--json]` / `jolts_all.py CUTFILE` / `jolts.py --film FILM.mp4 FILM.json` | Jolts INSIDE a shot (operator repositions, bumps, lurching pans) that motion_timeline's 10 fps / 1 s smoothing and end-only checks miss: per-frame phase correlation at the clip's own frame rate, flags abrupt speed changes. Every shot must be CLEAN before render; `--film` scans a finished render (run it at delivery too). |
| 3 | `cuts.py [--motion]` | Merges `cuts/ch1..N.json` into `cuts/film.json` on the film clock and checks: chapter tiling, clip edges (first 2 s / last 1 s), reuse/overlap, jump cuts, slow motion only on 60 fps clips and silent, mid-move cuts (C1/C2), share of cuts on beats/bars (C8). |
| 4 | `build_audio.py` | Film sound: each chapter's song from its chapter start at one steady level, ducked −9 dB **only under the spoken words** (transcript word timings, 0.4 s ramps). Dialogue is cleaned and levelled to −16 LUFS. Every other shot's own sound is at −30 LUFS, extended 0.5 s past each edge with 0.5 s fades, so it crossfades across cuts. Voice-overs come from `audio_source` (with `at` = chapter time) on any shot. Numpy premix, then two-pass loudnorm to −14 LUFS / −1.5 dBTP, plus `.srt`. |
| 5 | `render4k.py` | Renders straight to 3840x2160/30 from the raw clips with FFmpeg (no Tesseract, so no flash frames). Exact frame counts from the film clock; a gentle per-shot exposure balance (tone curve); the film title, place titles and fades composited in numpy; one resumable libx264 segment per chapter; the stem muxed as AAC. Run it detached. |
| 6 | `deliver4k.py [--copy-only] [--deliver DIR]` | Checks the export: stream durations, frame count, loudness, single-frame flashes and black frames, and cut-pair contact sheets (`checks/cuts_N.png`, Read them). Then `--copy-only` copies the film and its `.srt` to the delivery folder with no overwrite and compares SHA-256. |
| alt | `make_film.py` + `fvm.py CUTLIST` | Tesseract (`tsrct`) fallback: per-chapter part cut lists and a sliced audio stem, built and exported by Tesseract. Filmstrip every cut afterwards (see the flash-frame gotcha). |

Libraries the scripts import: `project.py` (reads `project.json`), `lowprio.py` (low priority, free RAM, pid checks on Windows/macOS/Linux), `fvm.py` (shot/audio helpers, `Lock`, phone support, the tsrct build) and `make_film.py` (`envelope`, `merge`, `subtitles`, `CLEAN`).

## Per-project files
- `project.json` (above).
- Phone clips: `phone_inventory.csv` beside the scripts (name, dur, fps, hdr) when the film uses any. Each phone shot needs `phone_y`, and every builder must pass it through. A lost `phone_y` centre-crops everything.
- If the footage drive must be unplugged mid-job: copy the footage to local disk, check file counts and byte totals, point `raw` and `catalog` at the copy, and message the running agents. Point them back and delete the copy at the end.
