# fcpxml-roughcut: Whisper word timestamps -> edl.json -> frame-accurate FCPXML

- **Author:** Bouliw (GitHub)
- **Source:** https://github.com/Bouliw/fcpxml-roughcut
- **Type:** Open-source scripts + LLM "brain" for talking-head rough cuts into Final Cut Pro
- **Why it is useful:** It shows clearly how to keep the LLM away from frame maths. The model makes judgement calls on text only; deterministic scripts do rational-time conversion, frame snapping and DTD validation.

## Pipeline
1. `transcribe.sh`: extract audio, then whisper.cpp with word-level segments. `languages.py` detects language per 30 s window for mixed-language clips.
2. `words.py`: a readable timestamped transcript flagging pauses, hesitations, repeats and suspect words. With `--audio` it aligns to audible pauses (`pauses.py`).
3. The LLM or a human writes `edl.json`, or `edl_from_ranges.py` turns kept-sentence ranges into cuts.
4. `make_fcpxml.py`, `make_srt.py`, and `render_preview.py` (1080p, -14 LUFS). `auto_edit.py` runs the whole chain.

## edl.json
- Required: `clips[]` in order, each with `file`, `in`, `out` (source seconds, snapped to frames).
- Optional per clip: `chapter`, `marker`, `role`, `split` (j/l) + `split_seconds`, `note`.
- Top-level: `project`, `vertical`, `format` (e.g. `"60000/1001"`), `markers`, `broll[]`, `music{file,in,at,duck,snap_broll}`.

## Frame accuracy techniques
- All time maths uses Python `Fraction`. 29.97 fps frames are `1001/30000 s`. Measured 59.9401 snaps to `60000/1001`, so there is no drift over hundreds of cuts.
- In and out points round to the **nearest source frame** (not the cut length), so adjacent cuts never drop or duplicate frames.
- Camera timecode is read from ffprobe, with drop-frame handled. Output is FCPXML 1.13 by default (1.10-1.12 optional), validated with `xmllint` against FCP's bundled DTD.
- J/L cuts use `audioStart`/`audioDuration`. Volume uses `adjust-volume`.

## Whisper heuristics
- Margins of about 0.08 s before the first word and 0.12 s after the last.
- Words lasting more than 3 s are bracketed as likely hallucinations and excluded. Runs of words sharing one timestamp (`≈`) get wider margins. Repeated runs of 5+ words are flagged.
- After assembly, `verify_edit.py` re-transcribes the edit to re-time subtitles.

## LLM usage
- Engines: Claude Code, a local OpenAI-compatible server (LM Studio/Ollama), or an API. It falls back to "keep all speech in order" if nothing answers.
- The prompt is text only (transcripts, clip names, unusable stretches, B-roll labels) and is saved to `brain-prompt.txt`.
- A `review.py` pass rereads the edit "as a viewer" and may change at most 10% of it, never reordering.

## Limitations
- Whisper timing is often early after pauses. Analysis samples 3 fps, so it misses single-frame glitches. Absolute paths. Rec.709 SDR only.
