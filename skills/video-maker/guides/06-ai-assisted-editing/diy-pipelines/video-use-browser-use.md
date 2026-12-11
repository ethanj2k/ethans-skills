# video-use (browser-use): edit videos with a coding agent via transcript-first EDLs

- **Author:** browser-use team, MIT
- **Sources:** https://github.com/browser-use/video-use (README) and https://github.com/browser-use/video-use/blob/main/SKILL.md
- **Type:** Open-source agent skill + helper scripts (for Claude Code, Codex, etc.)
- **Why it is well regarded:** It is a well-engineered public example of "an AI agent edits video". The LLM never watches the video; it **reads** a packed word-level transcript (about 12 KB) and asks for a filmstrip/waveform PNG only at decision points. It writes a JSON EDL, renders with ffmpeg, then **self-evaluates the render** before showing the user.

## Pipeline
`Transcribe -> Pack -> LLM reasons -> EDL -> Render -> Self-eval (max 3 fix passes)`
1. **Transcribe** each source once (ElevenLabs Scribe: word timestamps, diarisation, audio events like `(laughter)`). Cache per source. A fork swaps in local Whisper.
2. **Pack** into `takes_packed.md`, phrases broken on silences of 0.5 s or more or on speaker changes:
   `[002.52-005.36] S0 Ninety percent of what a web agent does is completely wasted.`
3. **Reason:** propose a plain-English strategy and **wait for user approval** before cutting.
4. **EDL** (`edl.json`): `version`, `sources{id: path}`, `ranges[{source,start,end,beat,quote,reason}]`, `grade`, `overlays[{file,start_in_output,duration}]`, `subtitles`, `total_duration_s`.
5. **Render:** extract each segment (applying grade and 30 ms fades), lossless `-c copy` concat, overlays with PTS shift, subtitles burned **last**.
6. **Self-eval:** run `timeline_view` on the *output* at ±1.5 s around every cut, looking for jumps, pops and hidden subs. Check `ffprobe` duration against the EDL, loudness via `ebur128`, and optionally a critic sub-agent.

## Numeric rules worth stealing
- Cut **only on word boundaries**. Pad cut edges by 30-200 ms (example: 50 ms before the first word, 80 ms after the last) to absorb 50-100 ms ASR drift.
- Silence gaps of 400 ms or more are clean cut points. 150-400 ms need a visual check. Under 150 ms is unsafe.
- Audio fades of 30 ms at every cut: `afade=t=in:st=0:d=0.03,afade=t=out:st={dur-0.03}:d=0.03`.
- Subtitles on the output timeline: `out_t = word.start - seg_start + seg_offset`. Chunks of about 2 uppercase words, breaking at pauses of 0.3 s or more, with a minimum cue of 0.35 s.
- Duck music by about -12 to -15 dB under speech. Master with two-pass loudnorm to -14 LUFS and true peak at or below -1 dBTP.
- Overlay timing: `setpts=PTS-STARTPTS+T/TB`.

## Adapting it to non-talking footage (travel/family)
Speech-first packing works for vlogs, toasts and speeches. For B-roll, add lines to the packed file per shot, e.g.
`[shot 0042 | 12.0-19.5s] caption:"kids on a jetty at sunset" ocr:"PIER 39" shake:0.12 blur:ok faces:2 gps:"Sausalito"`,
so the LLM can choose visuals with the same text-only interface.

## Limitations
- The default transcription is a paid API. Visual understanding comes only from on-demand composites.
- Designed around speech-led content.
