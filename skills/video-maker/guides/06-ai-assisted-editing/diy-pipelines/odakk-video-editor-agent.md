# OdakK/video_editor_agent: LangGraph agent over an indexed rush library, editing an OTIO timeline

- **Author:** OdakK (GitHub). No licence declared yet; the author asks to be contacted for reuse.
- **Source:** https://github.com/OdakK/video_editor_agent
- **Type:** Prototype open-source project (Python, LangGraph)
- **Why it is useful:** It is a compact reference architecture separating **slow deterministic analysis** from **interactive agent editing**, with OpenTimelineIO as the edit representation. Exactly the shape of a DIY "catalogue then cut" system.

## Offline analysis graph
`ingest -> audio_analysis -> video_analysis -> merge -> analysis_bundle.json`
- faster-whisper with VAD and word timestamps (model selectable, e.g. large-v3).
- PySceneDetect shots, one keyframe per shot, optional BLIP caption.
- Merge into **"timeline atoms"**: one shot plus its timecodes, what is said and what is seen.
- SQLite with an FTS5 keyword index, plus `all-mpnet-base-v2` sentence embeddings for semantic transcript search.

## Agent tools
`semantic_clip_search`, `keyword_clip_search`, `list_analyzed_shots`, `lookup_segment_context`, `initialize_timeline`, `insert_shot_into_timeline`, `cut_timeline_clip`, `describe_timeline`, `render_timeline_preview`. The agent always answers with shot IDs and timecodes.

## Output
- `timeline.otio`: non-destructive, convertible to EDL/FCPXML via OTIO adapters.
- An ffmpeg MP4 preview (rescaled and padded to the largest source; single track; no transitions or mixing).

## Run
```bash
uv sync && cp .env.example .env      # OpenAI/Azure key
python main.py --input-dir ./input_rushes --output-dir ./output
langgraph dev --allow-blocking       # chat with the agent in LangGraph Studio
```

## Limitations (author's list)
- Prototype. Semantic search re-embeds on every query. Captions are not yet in the semantic index.
- Single-track render. Slow on CPU. Diarisation and face/object tags are planned.
- Obvious upgrades: add CLIP/SigLIP image vectors, OCR text, and shake/blur scores to the atoms.
