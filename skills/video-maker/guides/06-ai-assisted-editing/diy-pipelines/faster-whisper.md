# faster-whisper (CTranslate2 Whisper)

- **Author:** SYSTRAN (Guillaume Klein et al.), MIT
- **Source:** https://github.com/SYSTRAN/faster-whisper
- **Type:** Library (reimplementation of Whisper inference on CTranslate2)
- **Why it is well regarded:** The README calls it "up to 4 times faster than openai/whisper for the same accuracy while using less memory", and it adds batching and Silero VAD. It is the backend inside WhisperX and many agent editors (OdakK/video_editor_agent, video-timeline-copilot).

## Benchmarks (13 min audio, from the README)
| Setup | Time | Memory |
|---|---|---|
| openai/whisper large-v2 fp16 (RTX 3070 Ti) | 2m23s | 4708 MB |
| faster-whisper fp16 | 1m03s | 4525 MB |
| faster-whisper fp16, batch 8 | **17s** | 6090 MB |
| faster-whisper int8, batch 8 | 16s | 4500 MB |
| small on CPU, openai fp32 (i7-12700K, 8 thr) | 6m58s | 2335 MB |
| small on CPU, faster-whisper int8, batch 8 | **51s** | — |

Note that openai/whisper defaults to beam 1 and faster-whisper to beam 5. Match these settings for fair comparisons.

## Usage for editing (word timestamps + VAD)
```python
from faster_whisper import WhisperModel, BatchedInferencePipeline
model = WhisperModel("large-v3", device="cuda", compute_type="float16")
# GPU low-mem: compute_type="int8_float16"; CPU: device="cpu", compute_type="int8"
segments, info = model.transcribe(
    "clip.wav", beam_size=5, word_timestamps=True,
    vad_filter=True, vad_parameters=dict(min_silence_duration_ms=500))
for s in segments:                      # generator: work happens while iterating
    for w in s.words:
        print(f"{w.start:.2f} {w.end:.2f} {w.word} p={w.probability:.2f}")

batched = BatchedInferencePipeline(model=WhisperModel("turbo", device="cuda", compute_type="float16"))
segments, info = batched.transcribe("clip.wav", batch_size=16)   # VAD on by default here
```
- The default VAD is conservative: it only removes silence longer than 2 s. Set `min_silence_duration_ms` around 300-500 for editing.
- `distil-large-v3` is supported. The README example uses `language="en", condition_on_previous_text=False`.
- GPU needs cuBLAS for CUDA 12 and cuDNN 9 (`pip install nvidia-cublas-cu12 nvidia-cudnn-cu12==9.*` + `LD_LIBRARY_PATH`). Pin older `ctranslate2` for CUDA 11.

## Tips
- `segments` is lazy. Wrap it in `list()` before timing or caching.
- Store word-level JSON (start, end, word, probability) per source file and cache it by file hash. Every later stage (cuts, captions, search) reads that cache.
- Low-probability words clustered in music sections are often hallucinations. Drop them.
