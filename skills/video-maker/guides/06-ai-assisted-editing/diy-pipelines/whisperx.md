# WhisperX: word-accurate timestamps + speaker diarisation

- **Authors:** Max Bain, Jaesung Huh, Tengda Han, Andrew Zisserman (Oxford VGG). "WhisperX: Time-Accurate Speech Transcription of Long-Form Audio", INTERSPEECH 2023, arXiv:2303.00747
- **Source:** https://github.com/m-bain/whisperX (BSD-2-Clause)
- **Type:** Research paper + library/CLI
- **Why it is well regarded:** Plain Whisper timestamps "can be inaccurate by several seconds". WhisperX fixes this with **forced phoneme alignment** (wav2vec2). It adds VAD-based batching (up to ~70x realtime with large-v2) and pyannote speaker labels. It is the go-to tool when you cut on words or need "who said what" at a wedding.

## Pipeline
1. **VAD** segments speech. This reduces hallucination and enables batching.
2. **Batched Whisper** runs on the faster-whisper backend. Large-v2 at beam 5 needs under 8 GB of VRAM.
3. **Forced alignment** with a language-specific wav2vec2 model gives word start and end times.
4. **Diarisation** with pyannote (`speaker-diarization-community-1`) assigns a speaker label per word.

## CLI
```bash
pip install whisperx
whisperx clip.wav --model large-v2 --batch_size 16 --compute_type float16 --highlight_words True
whisperx clip.wav --model large-v2 --diarize --min_speakers 2 --max_speakers 4 --hf_token $HF_TOKEN
whisperx clip.wav --compute_type int8 --device cpu
whisperx clip.wav --language de --align_model WAV2VEC2_ASR_LARGE_LV60K_960H
```
Diarisation needs a Hugging Face read token, and you must accept the pyannote model terms.

## Python
```python
import whisperx, gc, torch
device = "cuda"
model = whisperx.load_model("large-v2", device, compute_type="float16")
audio = whisperx.load_audio("clip.wav")
res = model.transcribe(audio, batch_size=16)
align_model, meta = whisperx.load_align_model(language_code=res["language"], device=device)
res = whisperx.align(res["segments"], align_model, meta, audio, device)
from whisperx.diarize import DiarizationPipeline
diar = DiarizationPipeline(token=HF_TOKEN, device=device)(audio)
res = whisperx.assign_word_speakers(diar, res)
# free GPU between stages if tight: del model; gc.collect(); torch.cuda.empty_cache()
```

## Limitations
- Tokens that are not in the alignment dictionary (numbers like "2014.", currency like "£13.60") get **no timing**. Interpolate them from their neighbours.
- Overlapping speech is handled poorly. The README admits diarisation "is far from perfect".
- You need a wav2vec2 model per language. en, fr, de, es and it are built in; others come from HF.
- `condition_on_prev_text` defaults to False.

## Editing tips
- Cut in the **gaps between aligned words**, padded by 50-150 ms, rather than at segment edges.
- Speaker labels make speech montages easy, e.g. "every line the best man says", or keep only speaker X's vows.
