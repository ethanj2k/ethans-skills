---
name: footage-catalog
description: Catalog a folder or drive of raw video footage (action cam, drone, phone, camera cards) so an agent can find and pick shots without watching hours of video — ffprobe inventory, keyframe frames and contact sheets, 16 kHz audio, local transcripts with word timings, per-day pages, notes and ratings, and a searchable review.html. Use when given new footage to catalog or index, before planning an edit with the video-maker skill, when adding clips to an existing catalog, or when searching footage for a moment ("find where we say happy birthday", "which clips have the sunset").
---

# Footage catalog

## Requirements

- **FFmpeg and ffprobe** on PATH (5.1+; 6+ recommended).
- **Python 3.9+** with **Pillow** and **numpy** (`pip install pillow numpy`).
- For transcripts: **faster-whisper** (`pip install faster-whisper`). It runs
  locally on CPU or NVIDIA GPU. The first run downloads the model (`small` is
  about 0.5 GB). Skip it with `--no-transcribe` if you don't need speech.
- Disk: the catalog takes about 1–3% of the footage size (frames plus FLAC
  audio).
- Works on Windows, macOS and Linux.

## What it makes

`scripts/catalog.py` reads the footage and never changes it. Everything goes
in the catalog folder:

| Output | What it is |
|---|---|
| `inventory.csv` | One row per clip: `name, id, path, dur, fps, width, height, rotation, hdr, codec, audio, created, make, model, lat, lon, size`. Used by the `video-maker` pipeline. |
| `catalog.csv` | The inventory, plus `day`, your notes (`rating, people, tags, desc`), the contact-sheet path and the transcript text. Search this first. |
| `items/<clip>/` | `meta.json`, `probe.json`, `frames/tNNNN.N.jpg` (a keyframe about every 5 s, named by clip time, HDR tone-mapped) and `sheet.jpg` (contact sheet with timestamps). |
| `audio/<clip>.flac` | 16 kHz mono, for transcription. |
| `transcripts/<clip>.json` | `{"segments": [{"start", "end", "text", "words": [{"t", "w"}]}]}` in clip seconds, plus `.txt` and `.srt`. |
| `days/YYYY-MM-DD.md` | One page per capture day: each clip's specs, contact sheet, notes and what was said. |
| `README.md` | Index: totals, days, formats, cameras, missing transcripts. |
| `review.html` | Every clip's contact sheet, notes and transcript, with a search box. Open it in a browser. |
| `notes.json` | Your notes per clip (see step 4). You write this one. |

## Steps

1. **Ask where.** Get the footage folder or drive, and where the catalog
   should go. The default is a `catalog/` folder beside the footage, or inside
   the footage folder if the user is happy with that (it's skipped when
   scanning). Treat the footage as read-only: never move, rename or delete
   anything in it. On removable drives, deletes usually skip the recycle bin,
   so they can't be undone.
2. **Run it in the background, at low priority.** It's resumable and skips
   finished clips, so start it detached and let it run:
   ```bash
   python <skill-dir>/scripts/catalog.py all "<footage>" "<catalog>" [--model small] [--language en]
   ```
   - Detach it so it survives the agent session. On Linux/macOS use
     `nohup … > catalog.out 2>&1 &`. On Windows use `Start-Process python
     -ArgumentList … -RedirectStandardOutput catalog.out -WindowStyle Hidden
     -PassThru`, then watch the PID.
   - Progress goes to `<catalog>/catalog.log`. Report real numbers when asked:
     clips done of total, and the elapsed time per clip.
   - To pause, create a file named `PAUSE` in the catalog folder. Delete it to
     resume.
   - Or run the steps separately: `scan`, then `transcribe`, then `report`.
     Use `--every 2` for denser frames on short, busy clips.
   - Model choice: `small` is a good default on CPU. Use `medium` or
     `large-v3` on a GPU, or when names and accents matter. Use `tiny` for a
     quick test. Pass `--language` when you know it: autodetect can misfire on
     clips that are mostly wind or music.
3. **Check the result.** Read `README.md`. Look for clips with audio but no
   transcript, `ERROR` lines in `catalog.log`, and odd formats (vertical
   clips, HDR, 60/120 fps for slow motion). Rerun to retry failures.
4. **Add notes (worth it for anything you'll edit).** Read the contact sheets
   (`items/<clip>/sheet.jpg`, or a whole day's page), then write
   `notes.json`:
   ```json
   {"CLIP_0001": {"desc": "wide of the beach at sunrise, slow pan right, then the kids run in",
                  "rating": 3, "people": ["Sam", "Alex"], "tags": ["beach", "sunrise", "slow-mo"]}}
   ```
   Keys are clip ids (file stems). `rating` is 1–3 (3 = a highlight, 1 =
   usable filler; leave out unusable clips). Ask the user for people's names
   and spellings rather than guessing. Run `report` again to merge the notes
   into the CSV, the day pages and `review.html`. For a big catalog, give one
   subagent per day page and merge their JSON.
5. **Fix transcripts that matter.** Speech-to-text mishears names, and
   invents words over wind and music. Correct the names in the `.json` and
   `.txt` for clips you plan to use (a find-and-replace across
   `transcripts/` for a name misheard the same way is fine). Never write out
   song lyrics that appear in a transcript.
6. **Tell the user** the totals, the days, anything that failed, and where
   `review.html` is.

## Searching a catalog

- Search `catalog.csv` by day, time, camera, format, notes, or the
  transcript's words. Then look at the contact sheet before picking.
- Frame times are keyframes about every 5 s, so treat catalog times as ±5 s.
  Find the exact in and out points from denser frames (the `video-maker`
  skill's `strip.py`), or from the transcript's word timings.
- To catch up after new footage is added, rerun `all` on the same folders.
  Only new clips are processed.

## Notes

- Clip id = the file stem. If two files share a stem (cameras restart their
  numbering), the id includes the folder path (`card2__DJI_0001`).
- Skipped: hidden files and folders, `._*` macOS sidecars, and `.LRV`
  low-res proxies.
- Camera clocks are often wrong or in different time zones. `created` comes
  from the file's metadata, or from its modified time if there's none. Sync
  multiple cameras by audio, not timestamps (see the `video-maker` skill).
- Privacy: everything runs locally. Don't upload footage, frames or audio to
  outside services unless the user agrees.
