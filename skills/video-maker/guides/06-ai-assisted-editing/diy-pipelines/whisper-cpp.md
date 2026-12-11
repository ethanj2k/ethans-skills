# whisper.cpp (C/C++ Whisper for CPU, Apple Silicon, Vulkan, CUDA)

- **Author:** Georgi Gerganov / ggml-org, MIT
- **Source:** https://github.com/ggml-org/whisper.cpp
- **Type:** Inference engine + CLI
- **Why it is well regarded:** It is dependency-free, runs fully on the GPU via Metal on Apple Silicon, supports quantised models and has built-in Silero VAD. It is the local engine used by fcpxml-roughcut and several Claude/Codex "watch a video" tools.

## Build and models
```bash
git clone https://github.com/ggml-org/whisper.cpp && cd whisper.cpp
cmake -B build            # add -DGGML_CUDA=1 | -DGGML_VULKAN=1 | -DWHISPER_COREML=1 ...
cmake --build build -j --config Release
sh ./models/download-ggml-model.sh large-v3-turbo
./models/download-vad-model.sh silero-v6.2.0
```
Model size on disk / in RAM: tiny 75 MiB / ~273 MB, base 142 MiB / ~388 MB, small 466 MiB / ~852 MB, medium 1.5 GiB / ~2.1 GB, large 2.9 GiB / ~3.9 GB.

## Audio prep (required unless built with FFmpeg support)
```bash
ffmpeg -i clip.mp4 -ar 16000 -ac 1 -c:a pcm_s16le clip.wav
```

## Transcribe
```bash
./build/bin/whisper-cli -m models/ggml-large-v3-turbo.bin -f clip.wav -t 8 \
  --vad -vm models/ggml-silero-v6.2.0.bin \
  -oj -osrt          # JSON + SRT outputs (see whisper-cli -h for the full output list)
./build/bin/whisper-cli -m models/ggml-base.en.bin -f clip.wav -ml 1   # ~word-level segments (experimental)
```
- VAD tuning: `--vad-threshold`, `--vad-min-speech-duration-ms`, `--vad-min-silence-duration-ms`, `--vad-max-speech-duration-s`, `--vad-speech-pad-ms`.
- Speaker turns: `-tdrz` with a tinydiarize model (`small.en-tdrz`).
- Quantise: `./build/bin/quantize models/ggml-base.en.bin models/ggml-base.en-q5_0.bin q5_0`.

## Limitations
- `-ml 1` word timing is experimental and less accurate than WhisperX alignment.
- Without FFmpeg support it only reads 16-bit WAV.
