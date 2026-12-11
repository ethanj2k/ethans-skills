---
name: video-maker
description: Make edited films from raw camera and phone footage (family, travel and event films, highlight reels, full edits, chapters) with FFmpeg, Python and shot-picking subagents, rendering straight to 4K, with the Tesseract CLI as an optional fallback. Covers planning with the user, music analysis, shot picking, cut validation, sound and subtitles, render, verification, delivery and the pitfalls hit in practice. Footage must be catalogued with the footage-catalog skill first. Use when starting, building, reviewing, delivering or cleaning up a video project from footage.
---

# Video maker

> **Catalog the footage first.** This skill works from a catalog, not raw footage: shot picking, cut checks, sound and subtitles all read the catalog's inventory, contact sheets and transcripts. Before planning anything, check that the footage folder has a catalog made by the `footage-catalog` skill (`inventory.csv` plus `transcripts/`). If it doesn't, or it's missing clips, run `footage-catalog` on it and wait for it to finish before going on.

## Requirements

- **FFmpeg and ffprobe** on `PATH`, version 6 or newer (8+ for the `-/filter_complex <file>` syntax the audio premix uses). It needs a full build with libx264, zscale (libzimg, for HDR tone-mapping), libvidstab (`stab`) and the `ebur128`/`loudnorm` filters. The gyan.dev "full" build (Windows), Homebrew `ffmpeg` (macOS) and most Linux distro packages include them.
- **Python 3.10+** with `numpy`, `Pillow` and `opencv-python-headless` (motion and jolt checks), plus `librosa` (music analysis). `psutil` is optional and gives more reliable RAM and process checks:
  `pip install numpy pillow opencv-python-headless librosa psutil`
- **A footage catalog** for the footage (required, made first), made by the `footage-catalog` skill in this repo. The pipeline reads its `inventory.csv` (`name, dur, fps, width, height, …`) and `transcripts/<clip stem>.json` (`{"segments": [{"start", "end", "text", "words": [{"t", "w"}]}]}`), and the pickers read its markdown pages and contact sheets.
- **An agent that can run subagents** (one shot picker per chapter) and launch long jobs detached.
- **Tesseract CLI** (`tsrct`, https://github.com/mirage-hq/Tesseract), *optional*. It's only needed for the `fvm.py`/`make_film.py` fallback build. The main path renders straight to 4K with FFmpeg (`render4k.py`). The scripts find `tsrct` on `PATH`, or use `TSRCT=/full/path/to/tsrct`.
- Title fonts (free from Google Fonts, under the SIL Open Font License; not bundled): **DM Serif Display Italic** as `fonts/DMSerifDisplay-Italic.ttf` beside the pipeline scripts, used by `render4k.py` (or set `title_font` in `project.json` to any .ttf). The Tesseract fallback also uses **Poppins Medium**; put both .ttf files in `fonts/`.
- Works on Windows, macOS and Linux. Tips that apply to one OS are marked as such.

## Editing craft

This skill covers **tools, workflow and gotchas**, plus the core craft rules below. The full editing guides ship with the skill in `guides/` (start at `guides/README.md`):
- `guides/MASTER-GUIDE-for-editing-agents.md`: the rules, plus a validation rubric (§12). Read §1–§6 before planning or briefing pickers.
- `guides/HOUSE-RULES-family-films.md`: defaults learnt from feedback on real family films. These win over the master guide.
- Genre depth, each with a README: `guides/01-travel/`, `02-family-home/`, `03-wedding/`, `04-pro-techniques/`, `05-tiktok-travel/`, `06-ai-assisted-editing/`.

If the user has their own preferences or house rules, those win over everything here. The rules the pickers must follow are written out in full in `scripts/pipeline/PICK-BRIEF.template.md`. The essentials:

- **Sequences, not single clips:** 3–8 shots per moment (wide → medium → close → detail), and consecutive shots of the same subject change size or angle.
- **Moves finish and settle** before the cut. Two moving shots back to back must move the same way, otherwise put a static shot between them. **No jolts inside a shot.**
- **Never use the first 2 s or the last 1 s of a clip** (the camera is settling). Trim to the moment.
- **Music leads:** one song per chapter, played whole, with chapters cut to the song's real end. Cut on bar lines, and change sequence at section boundaries. Shot length follows the song's energy.
- **Steady music:** the song ducks only under kept dialogue words. Every other shot keeps its own natural sound quietly underneath, crossfaded across cuts. That fixes "the music fades whenever nobody talks".
- **Talking only where it pays off.** Slow motion sparingly, only on landscapes, and silent. No filler: if footage runs short, end a song early at a section boundary rather than pad.

## Layout

All locations are per project. Ask the user where things are, and record the answers in the project's `project.json` (see `scripts/pipeline/README.md`):
- **Footage folder** (often an external drive) and its **catalog folder**. Treat both as **read-only**. Deleting on an external drive is often permanent (no Recycle Bin/Trash), so delete nothing there.
- **Project folder** (`<project>/`): `music/`, `sources/` (audio cache, phone clips, memos), `exports/` (`final/` holds the deliverables) and `.work/` (`notes.md`, `RESUME.md`, and one `<version>/` folder per cut holding `project.json`, scripts, `cuts/` and `checks/`). `PLAN.md` holds the plan only.
- **Delivery folder**: finished films are copied there with **no overwrite and a SHA-256 check**.
- **The proven pipeline** is a template in `scripts/pipeline/` (see its README): `music_analyze.py`, `strip.py`, `motion_timeline.py`, `jolts.py`/`jolts_all.py`, `PICK-BRIEF.template.md`, `cuts.py`, `build_audio.py`, `render4k.py`, `deliver4k.py`, plus the `project.py`, `lowprio.py`, `fvm.py` and `make_film.py` libraries. Copy it into `.work/<version>/`, then copy `project.example.json` to `project.json` and fill it in. `scripts/sync.py` (audio sync between recordings) and `scripts/motion_scan.py` (camera resets in an export) are extra tools that use the same `project.json`.

## Workflow
1. **Catalog first (required):** every later step reads the catalog. If the footage has no catalog yet, or new clips have been added since, run the `footage-catalog` skill on it and wait until it has finished, including transcripts and notes. Don't plan, brief pickers or set `raw`/`catalog` in `project.json` until it's done. Then read its `README.md` and day pages before planning.
2. **Plan with the user before building.** Ask about and record:
   - length (or "doesn't matter") and the feeling;
   - music: song files, whether songs play whole, private or online;
   - every audio source (phone memos, phone clips), names and spellings;
   - photos (yes/no), titles, delivery (4K only?);
   - anything to include or leave out.

   Late answers cause rebuilds. Write `PLAN.md` (and a memory entry, if your agent has persistent memory).
3. **Music analysis:** `music_analyze.py` → `checks/music.json`. Chapter lengths = the songs' real ends (`music_end_s`). Put them in `project.json` `chapters`.
4. **Shot picking with one subagent per chapter**, briefed with `PICK-BRIEF.md` (filled in from the template). The brief points at this skill and gives each chapter's length, clips, names and output format. Agents use `strip.py` (0.5 s scans, 0.2 s over every used range), `motion_timeline.py` (the ends) and `jolts.py` (the middle: must be CLEAN) on every shot, and write `cuts/chN.json` + `.md`. They finish with `jolts_all.py cuts/chN.json` → `all clean`. Answer their questions fast: they often hit footage shortfalls (decide: end a song early at a section boundary, never pad).
5. **Merge + validate:** `cuts.py`, then `jolts_all.py` on every cut file (including reused or older cut lists). Read every flag. Accept a flag only with a reason checked on a strip.
6. **Sound + subtitles:** `build_audio.py`. Check the `.srt` text for mishearings and fix them (names, place names, garbled fragments). Recurring fixes go in `project.json` `fix`/`sub_fix`.
7. **Render:** `render4k.py`, launched detached. The render needs only the sound stem at its final mux, so the audio build can run alongside it.
8. **Verify + deliver:** `deliver4k.py` (stream durations, frame count, loudness, flash/black scan, cut-pair sheets) and `jolts.py --film FILM.mp4 cuts/film.json` (no jolts inside shots). Read the sheets, then run `deliver4k.py --copy-only` to copy to the delivery folder with SHA-256. Tell the user the paths.
9. **Clean up:** scratch segments, any temporary local copy of the footage, leftover watcher processes. Record the delivery in `notes.md` (and memory, if your agent has it).

## Gotchas (all hit in practice)
### Rendering
- **Tesseract builds leave 1–2-frame grey flashes** at about half the shot ends: the background shows through (dozens per film). The direct FFmpeg render (`render4k.py`) avoids them. If you still use `tsrct`, filmstrip around **every** cut.
- **Raw-pipe colour tags:** when piping rawvideo into libx264, put `-color_primaries/-color_trc/-colorspace bt709 -color_range tv` on the **input** as well as the output. Otherwise ffmpeg treats the frames as full range and squeezes them (the picture came out about 3% flatter).
- **Frame-exact shots:** frames per shot = `round(end×30) − round(start×30)` on the film clock. Pad a short decode with `tpad=stop_mode=clone`. Time-based `-t` segments drift.
- **Per-shot exposure balance** with `curves` on the median luma: lift dark shots and only slightly tame bright ones. Bright shots looked wrong when darkened hard. Exposure pumping (sunsets): `deflicker=mode=pm:size=15`, applied **after** `format=yuv420p`, because 10-bit input renders black (`per_shot` → `vf_post` in `project.json`).
- **Media is placed at pixel size** in Tesseract (4K on a 1080p canvas shows the top-left quarter). New `tsrct` projects default to 1080×1920 portrait. `import-video` needs `--asset-id`, and every import rewrites the whole `.tsrct`.
- **Little-endian PCM (`pcm_s16le`) plays silent** inside Tesseract; use AAC.
- **4K files are about 4–6 GB:** too big for FAT32 sticks (use exFAT). YouTube takes them fine.
- **Subtitles:** a separate `.srt` only. An embedded `mov_text` track makes TVs stop at the last cue.
- **Render speed:** 4K x264 is CPU-bound, about 3–3.5 fps on a 6-core desktop CPU. Two chapter renders at once don't add throughput. `-preset fast` (`RENDER_PRESET=fast` or `"preset": "fast"`) is about 1.3x faster with no visible loss at CRF 18. All segments of one film must use the same preset (concat copies the first segment's SPS). Heavy `stab` (vidstab smoothing 40+) roughly halves a chapter's speed.
- **Residual wobble with one camera** (long handheld speech takes): no cut can remove it, but strong vidstab smoothing (40–45) turns jolts into gentle drift (worst jolt 1.24 → 0.26).
- **Long FFmpeg `select` expressions fail** (out of memory). Decode once at thumbnail size into numpy instead, as `deliver4k.py` does.
- `drawtext` needs `fontfile=`. FFmpeg 8 uses `-/filter_complex <file>`.

### Audio
- **FFmpeg `amix` stalls on long mixes** (it froze at exactly 64 MB of output). Use the numpy premix (`build_audio.premix_np`): it takes seconds.
- **A voice-over can be attached to a shot whose own audio is `ambient`/`none`** (`audio_source` with `at`). The builder must add the voice for any shot with `audio_source`, not just dialogue shots. One film lost most of its narration this way.
- **Pass every shot field through each layer** (`phone_y`, `speed`, `audio_source`, `per_shot`). A dropped `phone_y` centre-cropped every phone clip in one film.
- **Loudness:** about −14 LUFS integrated, true peak ≤ −1.5 dBTP, two-pass linear loudnorm. Dialogue about −16 LUFS, ambience about −30.
- Transcribers mishear names and invent words over music, so fix the `.srt`. **Never write out song lyrics** (content filters stop the agent). Time music from beats, bars and loudness.

### Footage and phone clips
- **Mid-shot jolts:** in one film the user saw "lots of random jolts, like the videographer starting a new shot without stopping recording", even though it passed every check. `motion_timeline.py` samples at 10 fps, smooths over ~1 s and only judges the shot ends, so a 0.2–1 s reframe in the middle passes, and `stab` doesn't hide it. Event videographers reframe constantly while rolling. `jolts.py` (per frame, at the clip's own fps) is the check. Catching it late cost a full 4K re-render.
- **iPhone clips** are portrait (rotation metadata) and often HLG HDR: tone-map with zscale + `tonemap=hable`, then crop a 1080×608 band at `phone_y`. **iCloud share links** (`share.icloud.com/photos/…`) resolve through CloudKit (`records/resolve` → `anonymousPublicAccess` token → `shared/records/query` with recordType `CPLAssetAndMasterByAssetDateWithoutHiddenOrDeleted` → `resOriginalRes.downloadURL`).
- **Phase-correlation motion** misreads big moving subjects (spinning bodies, wave foam) as camera pans. Confirm flags on a strip.
- **Camera clocks disagree:** sync by audio (`scripts/sync.py`), not timestamps. Hidden `._*`/XML sidecars sit beside the footage, so filter to media extensions.
- **The user may want to unplug the footage drive mid-job:**
  1. Copy the footage to local disk (Windows: `robocopy /E /MT:4`; macOS/Linux: `rsync -a`) and check file counts and byte totals.
  2. Repoint `raw`/`catalog` in `project.json` and message the running agents.
  3. Confirm no running process's command line contains the drive's path, then say it's safe.
  4. Copy the deliverables back when the drive returns, then delete the temporary copy and repoint.

  Windows may still say "in use" (process "System") for a minute after a big write; wait and retry.

### Running long jobs
- **Launch long jobs detached**, logging to a file, then watch the PID. Jobs started from a tool shell die with the session, and some agent shells kill their own background commands after about 30 minutes.
  - Windows: `Start-Process python -ArgumentList … -RedirectStandardOutput log -WindowStyle Hidden -PassThru`.
  - macOS/Linux: `nohup nice -n 10 python … > log 2>&1 &` (or `setsid` so it leaves the shell's process group).
- **Picker etiquette** (several agents decoding 4K at once caused heavy paging): tools run at **idle** priority (`lowprio.low_priority(idle=True)`: idle class on Windows, `nice 19` elsewhere), one decode at a time per agent, and a pause while free RAM is below 3 GB. With that, 7 pickers ran beside a 4K render without slowing it.
- **Subagents can die on API timeouts:** resume them and they continue from their files. A finished agent stops getting notices about its own detached render, so watch the PID yourself.
- **Several agents or projects on one machine:** heavy steps hold `fvm.Lock` (lock files in `$VIDEO_LOCK_DIR`, or `.coord/` beside the project; it caps concurrent jobs and checks RAM). Point every project at the same lock dir. Never kill processes by name: that once killed other sessions' monitors. Kill your own by PID.
- **`tail -f` watchers outlive their monitor** and keep files open. Kill your own leftovers by PID when a watch ends.
- **Patching paths in Python heredocs:** backslash escapes (`\F`, `\U`, `\n` inside strings) corrupt Windows paths. Use raw strings or a file edit tool, and re-grep afterwards.
- **Disk:** a 4K render needs about twice the film's size free (segments + final). Check first. Ask before deleting anything that isn't a verified duplicate or your own scratch, and never delete on the footage drive.

### Windows notes
- Killing a process doesn't kill its children: `Stop-Process` leaves them running, so walk the tree by `ParentProcessId`.
- **Protected-path guard:** some agent shells block `Remove-Item` with `$var\path`. Use explicit paths (`rm -rf "<drive>:/…/dir"` from Git Bash).
- **The console is cp1252:** printing `ʻ` and other non-Latin characters crashes Python's `print`, while the file write before it succeeds. Write UTF-8 files, and don't print them.
- FFmpeg installed by winget is linked from `Microsoft\WinGet\Links` in your local app-data folder. Add that folder to `PATH` if `ffmpeg` isn't found.

## Being a good guest
- Background jobs: low priority, capped threads, resumable, logs to files. Report pauses and failures, and answer the user's "status/ETA" questions with real numbers (frames done, fps, finish time).
- Record decisions, checks and fixes in `.work/notes.md` and `RESUME.md`. If your agent has persistent memory, update it when something is delivered or the user gives a new rule.
- Previews: give file paths (spaces and brackets break inline embeds).
