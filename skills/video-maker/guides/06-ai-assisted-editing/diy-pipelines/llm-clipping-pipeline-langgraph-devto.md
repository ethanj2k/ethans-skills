# "How I built an AI video clipping pipeline with LangGraph, Whisper and FFmpeg" (engineer write-up)

- **Author:** Abhisek Mishra (DEV Community)
- **Source:** https://dev.to/abhisek_mishra/how-i-built-an-ai-video-clipping-pipeline-with-langgraph-whisper-and-ffmpeg-4nfh
- **Type:** Engineering blog post
- **Why it is useful:** It is an honest post-mortem of moving from a single script to a staged graph. Its lessons apply directly to any DIY editing pipeline.

## Pipeline
1. **Transcription:** local Whisper with word timestamps (yt-dlp for URLs).
2. **Clip selection:** an LLM picks the top 3 moments, each needing "a clear beginning and end", to "make sense without surrounding context", and to be scroll-stopping. It returns start and end plus a reason.
3. **Focus detection:** face or subject location sets the 9:16 crop. If detection fails it **falls back to a centre crop** via a conditional edge.
4. **Render:** FFmpeg crop, burned captions, platform presets.

## Lessons
- A monolithic script meant one bad LLM choice forced re-transcription. **Isolate stages and cache their outputs** so each can be retried or tested alone, e.g. test selection with saved transcripts.
- Emit per-stage progress events. Users found that the most reassuring part of the UI.
- Transcript-only selection works for talk-heavy content but **fails on B-roll-heavy video**. The author plans frame-level visual analysis, which is the gap CLIP, VLM captions and OCR fill.
- Multi-person framing is still hard.

## Note
The post doesn't publish its prompts, JSON schema or ffmpeg commands. See `video-use-browser-use.md` and `fcpxml-roughcut.md` for concrete schemas.
