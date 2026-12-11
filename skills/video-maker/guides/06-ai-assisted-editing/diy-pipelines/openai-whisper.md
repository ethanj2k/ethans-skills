# OpenAI Whisper (reference implementation)

- **Author:** OpenAI (Radford et al., "Robust Speech Recognition via Large-Scale Weak Supervision", 2022)
- **Source:** https://github.com/openai/whisper
- **Type:** Open-source model + reference Python package (MIT, code and weights)
- **Why it is well regarded:** It is the model behind nearly every open transcription stack: faster-whisper, whisper.cpp, WhisperX. It handles multilingual transcription, X-to-English translation and language ID.

## Install
```bash
pip install -U openai-whisper      # needs ffmpeg on PATH
```

## Models
| Size | Params | VRAM | Speed vs large |
|---|---|---|---|
| tiny / tiny.en | 39M | ~1 GB | ~10x |
| base / base.en | 74M | ~1 GB | ~7x |
| small / small.en | 244M | ~2 GB | ~4x |
| medium / medium.en | 769M | ~5 GB | ~2x |
| large (v3) | 1550M | ~10 GB | 1x |
| turbo | 809M | ~6 GB | ~8x |

- `.en` models are better for English at tiny and base sizes.
- `turbo` is an optimised large-v3. It **cannot translate**: `--task translate` returns the original language. Use medium or large for translation.

## Usage
```bash
whisper clip.wav --model turbo                       # transcribe (turbo is default)
whisper clip.wav --model medium --language Japanese --task translate
whisper clip.wav --model turbo --word_timestamps True --output_format json   # see whisper --help
```
```python
import whisper
m = whisper.load_model("turbo")
r = m.transcribe("clip.wav", word_timestamps=True)
for seg in r["segments"]:
    print(seg["start"], seg["end"], seg["text"])
```
It processes 30 s windows sequentially.

## Limitations for editing pipelines
- Segment timestamps can be off by a lot. Word timestamps come from cross-attention heuristics and are approximate.
- It can **hallucinate text over silence or music**, which is common in travel and wedding footage. Run VAD first (faster-whisper/WhisperX) or drop segments with a high no-speech probability.
- It is the slowest of the implementations. Prefer faster-whisper (speed), WhisperX (word alignment + speakers) or whisper.cpp (CPU, Apple Silicon).
