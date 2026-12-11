# Gemini API video understanding (captioning, timestamps, clip search via a hosted VLM)

- **Author:** Google (Gemini API docs)
- **Source:** https://ai.google.dev/gemini-api/docs/video-understanding
- **Type:** Official API documentation
- **Why it is well regarded:** Gemini takes whole videos natively, audio included, with per-second timestamps. That makes it the easiest hosted option for "describe every shot, list highlights with MM:SS" in a pipeline.

## Input methods
| Method | Limit | Use when |
|---|---|---|
| Files API | 20 GB paid / 2 GB free per file | Long (10 min+), large (100 MB+) or reused files. Upload, poll until `ACTIVE`, reference by URI |
| Inline bytes | Keep the total request under ~20 MB | Short one-off clips |
| YouTube URL | Public videos only; free tier capped at 8 h/day | Already-published material |

Formats: mp4, mpeg, mov, avi, x-flv, mpg, webm, wmv, 3gpp.

## Sampling and cost (static processing mode)
- Default sampling is **1 fps**. Audio is processed at 1 Kbps mono. A timestamp is added every second.
- Per frame: 66 tokens at low media resolution, 258 tokens otherwise. Audio is 32 tokens/s.
- That works out to about **100 tokens/s at low resolution** or about 300 tokens/s at high.
- With a 1M-token context, that is roughly 3 h of video at low resolution or 1 h at high.
- Fast action can be missed at 1 fps. Raise `fps` for sports or kids running, and lower it (e.g. 0.5) for static talks.

## Controls
- Refer to moments in prompts as `MM:SS`.
- Clipping and frame rate are set in the `processing` object in static mode: `{"type":"static","start_offset":1200,"end_offset":1500}` or `{"type":"static","fps":0.5}`.
- An **agentic** processing mode is the suggested default on newer Flash models. It navigates long video on demand and claims up to 88% fewer tokens on long content. Use static mode for clips under 5 minutes or when you need frame-level precision.
- Put the text prompt after the video. Use streaming or background mode for long jobs.

## Python sketch (from the docs, condensed)
```python
from google import genai
import time
client = genai.Client()
f = client.files.upload(file="day3_beach.mp4")
while not f.state or f.state.name != "ACTIVE":
    time.sleep(5); f = client.files.get(name=f.name)
resp = client.interactions.create(
    model="gemini-3.8-flash",   # use a current model id
    input=[{"type": "video", "uri": f.uri, "mime_type": f.mime_type,
            "processing": {"type": "static", "fps": 1}},
           {"type": "text", "text": PROMPT}])
print(resp.output_text)
```
(The client API shape has changed across SDK versions. Check the docs for your installed `google-genai` version.)

## Prompt pattern for cataloguing
Ask for JSON with one object per shot or moment, including: `start` and `end` (MM:SS), `description`, `people_count`, `location_guess`, `on_screen_text`, `camera_motion` (static/pan/handheld-shaky), `quality_issues` (blur, exposure, obstruction), `highlight_score` 1-5, and `reason`. Validate the JSON. Then **snap the returned times to your own shot boundaries**, because model timestamps are 1 s granular and can drift.

## Limitations
- Timestamps have roughly 1 s precision at the default sampling. Do not cut directly on them without snapping.
- It is a cloud service with privacy implications for family footage. Cost scales with duration.
- Model outputs can hallucinate details. Cross-check counts and text against OCR and the transcript.
