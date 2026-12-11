# DIY / open-source / scriptable AI video-editing pipelines

These are guides to building your own footage pipeline:
- **catalogue and search** (shots, embeddings, VLM captions, faces, metadata, OCR)
- **transcribe** (Whisper family)
- **score shake and blur**
- **stabilise**
- **decide where to cut** (silence, motion, beats, highlights, LLM edit decision lists)
- **assemble** (ffmpeg, OTIO, MoviePy)

Each file has the source URL, why the source is well regarded, an extraction of commands, parameters and thresholds, and limitations. Everything here was fetched from or confirmed against its source on 2026-10-02.

## Index

### Cataloguing and search
- [pyscenedetect.md](pyscenedetect.md): Shot detection CLI and API. Detector defaults (content 27, adaptive 3.0), `--stats` tuning, and EDL/FCPXML/OTIO export. https://www.scenedetect.com/docs/latest/
- [transnetv2-shot-boundary-detection.md](transnetv2-shot-boundary-detection.md): Neural shot-transition detector. Use it when dissolves and fades matter. https://github.com/soCzech/TransNetV2
- [ffmpeg-analysis-filters.md](ffmpeg-analysis-filters.md): Frame sampling (fps, I-frames, scene>0.4), plus scdet, blurdetect, freezedetect, silencedetect and mpdecimate, with defaults. https://ffmpeg.org/ffmpeg-filters.html
- [open-clip-siglip-semantic-video-search.md](open-clip-siglip-semantic-video-search.md): OpenCLIP/SigLIP2 model choice, plus the embed-per-shot, average-and-cosine search pattern. https://github.com/mlfoundations/open_clip
- [gemini-video-understanding.md](gemini-video-understanding.md): Hosted VLM video captioning: 1 fps sampling, about 100 tokens/s, MM:SS timestamps, fps and clipping controls. https://ai.google.dev/gemini-api/docs/video-understanding
- [qwen-vl-local-video-understanding.md](qwen-vl-local-video-understanding.md): Local Qwen3-VL video captioning and temporal grounding, with qwen-vl-utils and vLLM settings. https://github.com/QwenLM/Qwen2.5-VL
- [face-clustering-dbscan.md](face-clustering-dbscan.md): Face embeddings plus DBSCAN to group people across footage, with tuning caveats. https://pyimagesearch.com/2018/07/09/face-clustering-with-python/
- [exiftool-video-metadata-gps.md](exiftool-video-metadata-gps.md): Metadata catalogue, GPX from video (`-ee3`), GoPro GPMF tags, and the QuickTime UTC gotcha. https://exiftool.org/geotag.html
- [gopro-gpmf-parser.md](gopro-gpmf-parser.md): GoPro gyro, accelerometer and GPS streams, their rates, and a gyro-based shake score. https://github.com/gopro/gpmf-parser
- [lave-llm-agent-video-editing-paper.md](lave-llm-agent-video-editing-paper.md): IUI'24 paper. Language-augmented footage and a plan-and-execute LLM editing agent. https://arxiv.org/abs/2402.10294

### Transcription
- [openai-whisper.md](openai-whisper.md): Reference Whisper. Model table; turbo can't translate. https://github.com/openai/whisper
- [faster-whisper.md](faster-whisper.md): CTranslate2 Whisper, about 4x faster, with batching, Silero VAD and word timestamps. https://github.com/SYSTRAN/faster-whisper
- [whisperx.md](whisperx.md): wav2vec2 forced alignment for accurate word times, plus pyannote diarisation. https://github.com/m-bain/whisperX
- [whisper-cpp.md](whisper-cpp.md): C++ Whisper for CPU, Metal, CUDA and Vulkan, with VAD and quantisation. https://github.com/ggml-org/whisper.cpp

### Shake and blur detection, and stabilisation
- [vid-stab-ffmpeg-two-pass.md](vid-stab-ffmpeg-two-pass.md): vidstabdetect and vidstabtransform parameters (README vs ffmpeg-default differences), recipes, gotchas, and reading the transforms as a shake score. https://github.com/georgmartius/vid.stab
- [gyroflow.md](gyroflow.md): Gyro-data stabilisation. Recommended settings, CLI batch flags, metadata export. https://docs.gyroflow.xyz/app/
- [opencv-video-stabilization-learnopencv.md](opencv-video-stabilization-learnopencv.md): Feature-track, affine, smooth-trajectory stabiliser, and its jitter metric. https://learnopencv.com/video-stabilization-using-point-feature-matching-in-opencv/
- [opencv-optical-flow-motion-scoring.md](opencv-optical-flow-motion-scoring.md): LK and Farneback parameters, and turning flow into activity, pan and shake signals. https://docs.opencv.org/4.x/d4/dee/tutorial_optical_flow.html
- [blur-detection-laplacian-variance.md](blur-detection-laplacian-variance.md): Variance-of-Laplacian focus measure, with relative thresholds for video. https://pyimagesearch.com/2015/09/07/blur-detection-with-opencv/

### Deciding where to cut
- [auto-editor.md](auto-editor.md): Silence and motion cutting (default audio threshold 4%, margin 0.2 s) with Premiere, Resolve, FCP and Kdenlive export. https://github.com/WyattBlue/auto-editor
- [jumpcutter.md](jumpcutter.md): The original silence-speedup script (unmaintained; lineage only). https://github.com/carykh/jumpcutter
- [librosa-beat-tracking.md](librosa-beat-tracking.md): `beat_track` parameters and a cut-to-beat recipe. https://librosa.org/doc/0.11.0/generated/librosa.beat.beat_track.html
- [madmom-beat-downbeat-tracking.md](madmom-beat-downbeat-tracking.md): RNN+DBN beat and downbeat tracking. Models are non-commercial. https://github.com/CPJKU/madmom
- [moment-detr-qvhighlights.md](moment-detr-qvhighlights.md): Query-based moment retrieval and 2 s saliency (highlight) scores, with an own-video demo. https://github.com/jayleicn/moment_detr
- [video-use-browser-use.md](video-use-browser-use.md): Agent skill using a transcript-first EDL, ffmpeg render and self-eval loop. Concrete padding and fade numbers. https://github.com/browser-use/video-use
- [fcpxml-roughcut.md](fcpxml-roughcut.md): Whisper words to edl.json to frame-accurate FCPXML using Fraction time maths. The LLM only makes judgement calls. https://github.com/Bouliw/fcpxml-roughcut
- [odakk-video-editor-agent.md](odakk-video-editor-agent.md): LangGraph agent over a SQLite+FTS5+embedding rush index, editing an OTIO timeline. https://github.com/OdakK/video_editor_agent
- [llm-clipping-pipeline-langgraph-devto.md](llm-clipping-pipeline-langgraph-devto.md): Engineer post-mortem. Staged graph, caching, and why transcript-only selection fails on B-roll. https://dev.to/abhisek_mishra/how-i-built-an-ai-video-clipping-pipeline-with-langgraph-whisper-and-ffmpeg-4nfh

### Assembly and export
- [ffmpeg-concat-demuxer-assembly.md](ffmpeg-concat-demuxer-assembly.md): Extract segments with normalised encodes, then lossless concat, then overlays and subs last. https://ffmpeg.org/ffmpeg-formats.html#concat-1
- [opentimelineio.md](opentimelineio.md): OTIO data model, building a cut in Python, adapters (EDL, FCPXML, AAF), otiotool. https://opentimelineio.readthedocs.io/
- [moviepy.md](moviepy.md): MoviePy v2 API (`subclipped`, `with_*`), and when not to use it. https://zulko.github.io/moviepy/

### OCR in video pipelines (Tesseract-first, plus complements)
- [ocr-tesseract-improve-quality.md](ocr-tesseract-improve-quality.md): Official tessdoc checklist (scale, binarisation, invert, borders, alpha, dictionaries) and the full PSM table mapped to video uses. https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html
- [ocr-tesseract-cli-psm-oem-output-formats.md](ocr-tesseract-cli-psm-oem-output-formats.md): `--oem`, `--psm`, `-l a+b`, `-c` variables, TSV and hOCR word boxes and confidence. https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html
- [ocr-tesseract-traineddata-best-vs-fast.md](ocr-tesseract-traineddata-best-vs-fast.md): tessdata vs _best vs _fast, legacy engine support, language codes. https://tesseract-ocr.github.io/tessdoc/Data-Files.html
- [ocr-pytesseract.md](ocr-pytesseract.md): pytesseract API, `image_to_data` DICT with a confidence-filter helper, timeouts. https://github.com/madmaze/pytesseract
- [ocr-video-frame-preprocessing.md](ocr-video-frame-preprocessing.md): Grayscale, 3x cubic upscale, blur, Otsu or adaptive, invert, open, 10 px border; ROI and deskew; regex and temporal validation. (tessdoc + technetexperts + PyImageSearch)
- [ocr-frame-sampling-and-dedup.md](ocr-frame-sampling-and-dedup.md): fps, I-frame, scene and mpdecimate sampling; ROI change gate; fuzzy merge of repeated OCR into time ranges (videocr thresholds 65/90).
- [ocr-scene-text-detection-east-db.md](ocr-scene-text-detection-east-db.md): EAST and DB detectors (OpenCV high-level API parameters) in front of Tesseract, with 5-10% ROI padding. https://pyimagesearch.com/2018/09/17/opencv-ocr-and-text-recognition-with-tesseract/
- [ocr-videocr.md](ocr-videocr.md): Tesseract hard-sub extractor. `conf_threshold=65`, `sim_threshold=90`, bottom-half crop. https://github.com/apm1467/videocr
- [ocr-video-subtitle-extractor.md](ocr-video-subtitle-extractor.md): PaddlePaddle-based hard-sub to SRT, 87 languages, fast/auto/accurate modes. https://github.com/YaoFANGUK/video-subtitle-extractor
- [ocr-easyocr.md](ocr-easyocr.md): CRAFT+CRNN scene-text OCR, 80+ languages. https://github.com/JaidedAI/EasyOCR
- [ocr-paddleocr.md](ocr-paddleocr.md): PP-OCRv5/v6 CLI and Python, threshold defaults, model tiers. https://github.com/PaddlePaddle/PaddleOCR
- [ocr-doctr.md](ocr-doctr.md): PyTorch DBNet/PARSeq OCR with rotated boxes and structured export. https://github.com/mindee/doctr
- [ocr-apple-vision.md](ocr-apple-vision.md): On-device VNRecognizeTextRequest (accurate/fast, language correction, normalised boxes). https://developer.apple.com/documentation/vision/recognizing-text-in-images
- [ocr-google-cloud-vision.md](ocr-google-cloud-vision.md): TEXT_DETECTION vs DOCUMENT_TEXT_DETECTION, response shape, language hints. https://docs.cloud.google.com/vision/docs/ocr
- [ocr-vhs-camcorder-date-stamps.md](ocr-vhs-camcorder-date-stamps.md): Reading burned-in VHS/camcorder dates: crop, threshold, `--psm 7 digits`, regex, temporal vote, write back. https://www.linkedin.com/pulse/using-computer-vision-extract-vhs-timestamps-under-40-alex-cummaudo
- [ocr-engine-comparison-when-to-use.md](ocr-engine-comparison-when-to-use.md): Decision table covering Tesseract, EasyOCR, Paddle, docTR, Apple, Google and VLMs.
- [ocr-cataloguing-use-cases-and-merged-index.md](ocr-cataloguing-use-cases-and-merged-index.md): Travel, family and wedding uses; a per-shot index schema merging OCR, Whisper, CLIP, GPS and quality scores; hybrid search.

---

## End-to-end reference pipeline

Principle (from LAVE, video-use and fcpxml-roughcut): **turn footage into compact, timestamped text and numbers. Let an LLM (or rules) choose by shot ID. Let deterministic code do frame maths and rendering.** Cache every stage's output per source file, keyed by a content hash, so you can re-run any later stage without redoing the earlier ones.

```
ingest -> catalogue (shots, metadata, keyframes, embeddings, captions, faces, OCR)
       -> transcribe -> quality scoring (shake, blur, exposure, audio)
       -> stabilise (selected shots only) -> select & cut (rules + LLM EDL)
       -> assemble -> export (render and/or NLE timeline)
```

### 0. Layout
```
project/
  raw/                 # untouched originals (read-only)
  work/<clip_id>/      # per-source caches: meta.json, shots.csv, frames/, words.json, ocr.json, scores.json, *.trf
  index.sqlite         # shots table + FTS5 + vector ids
  edit/                # edl.json, cut.otio, cut.fcpxml, segments/, final.mp4
```

### 1. Ingest
- Copy cards to `raw/` and checksum them (`sha256sum`). Never edit originals.
- Metadata and GPS: `exiftool -json -G1 -n -ee -api LargeFileSupport=1 -r raw/ > work/meta.json`. GPX per clip: `exiftool -p gpx.fmt -ee3 clip.MP4 > clip.gpx`.
- Normalise time: decide per device whether CreateDate is UTC (`-api QuickTimeUTC`) or local.
- Proxies for analysis (fast, small): `ffmpeg -i clip.MP4 -vf scale=640:-2 -c:v libx264 -crf 28 -preset veryfast -an work/<id>/proxy.mp4`.
- Old tapes: capture, then run the OCR date-stamp pass (step 4b) to recover real dates. Split sessions on date or time discontinuities.

### 2. Catalogue: shots and keyframes
- Edited material with dissolves: TransNetV2. Raw camera clips: `scenedetect -i proxy.mp4 -m 1.5s detect-adaptive list-scenes save-images -n 3 -o work/<id>/`.
- Pick the representative frame per shot as the sharpest of its 3 (Laplacian variance), excluding motion peaks.

### 3. Catalogue: semantics
- **Embeddings:** OpenCLIP `ViT-SO400M-16-SigLIP2-384` (or `ViT-L-14` DataComp on smaller GPUs). Average the frame embeddings per shot, keep per-frame vectors, and store them in FAISS or sqlite-vec.
- **Captions:** local Qwen3-VL-8B per shot (`fps=1`, `max_pixels≈360*420`), or Gemini static mode at `fps=1` for cloud. Ask for JSON: description, people_count, on_screen_text, camera_motion, quality_issues, highlight_score, reason. Snap any returned times to shot boundaries.
- **Faces:** detect on representative frames, embed, then DBSCAN. Name the clusters once.

### 4. Transcribe
- Speech-heavy (toasts, vows, vlogs): `whisperx audio.wav --model large-v2 --diarize --min_speakers 1 --max_speakers 6 --hf_token $HF` for word-accurate times and speakers.
- Bulk and fast: faster-whisper `large-v3`/`turbo`, `word_timestamps=True, vad_filter=True, vad_parameters=dict(min_silence_duration_ms=500)`, `compute_type="int8_float16"`.
- CPU or Mac: whisper.cpp `large-v3-turbo` with `--vad -vm ggml-silero-v6.2.0.bin -oj`.
- Drop hallucinations: words lasting more than 3 s, low-probability words in music sections, repeated runs.

### 4b. OCR (Tesseract-first)
- **Sample:** for each shot, its 1-3 representative frames plus scene-change frames (`select='gt(scene\,0.3)'`). For sources with overlays (tapes, screen recordings), use ROI crops at `fps=1`, gated by ROI change.
- **Detect** text boxes with a DB/EAST detector (OpenCV `TextDetectionModel_DB`, 736 px). No boxes means `has_text=false`, i.e. clean B-roll.
- **Recognise:**
  - Fixed overlays (date stamps, subtitles): crop, then grayscale, 3x cubic upscale, Gaussian 3x3, Otsu, invert if light-on-dark, open 2x2, 10 px white border. Run `tesseract --oem 1 --psm 7 -l eng` with `tessdata_best`, a whitelist and a regex.
  - Scene text: pad the detector box 8%, apply the same preprocessing, then `--psm 7`/`8`. Or route to PaddleOCR or EasyOCR (see below).
  - Keep words with conf of 60 or more. Use `image_to_data` (TSV) to keep boxes.
- **Dedupe:** merge repeated readings into time ranges (fuzzy ratio around 88-90, max gap 1.5 s, majority vote). Validate dates and times with monotonic temporal checks.
- **Use:** OCR tokens go into the FTS index. Place names are cross-checked against GPS reverse-geocodes. Camcorder dates are written back as `creation_time`.

### 5. Quality scoring (per shot, stored as numbers the selector and LLM can read)
- **Shake:**
  - Best: gyro (GoPro GPMF `GYRO`, or `gyroflow clip.mp4 --export-metadata 3:camera.json`). Take the RMS of high-passed angular speed (subtract a 1 s moving average).
  - Otherwise: per-frame global motion from `vidstabtransform=debug=1` (`global_motions.trf`), or Farneback flow on a 320 px proxy at 5-10 fps (`calcOpticalFlowFarneback(prev,next,None,0.5,3,15,3,5,1.2,0)`). Use the median flow vector minus its 1 s moving average, take the RMS, and divide by width.
  - Flag the top decile of your own footage as "wobbly".
- **Blur:** `cv2.Laplacian(gray640, cv2.CV_64F).var()` relative to the shot or trip median (blurry if below 0.5x median). Or `blurdetect=block_width=32:block_height=32:block_pct=80`.
- **Dead or static:** `freezedetect=n=0.001:d=2`, auto-editor `motion` under 0.02, or very low flow magnitude.
- **Audio:** `silencedetect=n=-35dB:d=0.5`, RMS/LUFS per shot (`ebur128`). Use beats only if a music bed is planned.
- **Activity / highlight:** flow magnitude peaks, VLM `highlight_score`, Moment-DETR saliency for intent queries.

### 6. Stabilise (only shots that are selected and moderately shaky)
- Gyro available: **Gyroflow** CLI, `gyroflow sel_*.MP4 --preset cam.gyroflow -t _stab -p "{ 'codec': 'H.265/HEVC', 'bitrate': 150, 'use_gpu': true, 'audio': true }"`. Default algorithm, smoothness 0.5, FOV 1.0, dynamic zoom.
- No gyro: **vid.stab** two-pass on the trimmed range:
  ```bash
  ffmpeg -ss IN -to OUT -i clip.mp4 -vf vidstabdetect=shakiness=8:accuracy=15:mincontrast=0.2:result=s.trf -f null -
  ffmpeg -ss IN -to OUT -i clip.mp4 -vf "vidstabtransform=input=s.trf:smoothing=20:optzoom=1:interpol=bicubic,unsharp=5:5:0.8:3:3:0.4" -c:v libx264 -crf 18 seg_stab.mp4
  ```
- Reject instead of stabilising when shake is extreme **and** blur is high. Stabilisation can't remove motion blur.

### 7. Select and cut
- **Rules first (cheap):**
  - Drop shots under 1 s or with freeze, blur or extreme shake.
  - Trim speech with auto-editor-style logic: cut on silences of 400 ms or more, pad 50 ms before and 80 ms after words (video-use numbers), snapped to word boundaries.
  - Snap B-roll in-points to motion peaks.
- **LLM pass:** render one line per shot:
  ```
  [clip s17 84.2-96.9 | 2026-07-14 Amalfi] said:"..." saw:"..." text:"SPIAGGIA GRANDE" faces:3 shake:low blur:ok score:4
  ```
  Ask for JSON `ranges[{source,start,end,reason}]` within a target duration. Require approval of a plain-English plan before rendering (LAVE, video-use).
- **Music:** `librosa.beat.beat_track` (or madmom downbeats). Allocate the best shots to the strongest accents and fit shot lengths to beat multiples.
- **Validate:** every range lies inside its source and shot. Snap to frames with `Fraction` rational maths (fcpxml-roughcut).

### 8. Assemble
- **Render path:** per-range extract with a normalised encode (scale/pad, fps, yuv420p, 48 kHz, 30 ms `afade` in and out), then `ffmpeg -f concat -safe 0 -i list.ffconcat -c copy joined.mp4`, then overlays, then subtitles **last**, then two-pass `loudnorm` to -14 LUFS / -1 dBTP.
- **Editor path:** write `cut.otio` (OpenTimelineIO) and convert it to FCPXML/EDL. Or use `scenedetect save-fcp`, or `auto-editor --export resolve`. Then finish in Resolve, FCP or Kdenlive.
- Use MoviePy only for title cards and compositing that ffmpeg filtergraphs make awkward.

### 9. Export and self-check
- `ffprobe` the duration against the EDL total. Run `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -` and check the loudness. Make a filmstrip around every cut (video-use's self-eval) to catch flashes and pops. Allow at most 3 fix passes.
- Write captions from word timestamps re-based to the output timeline: `out_t = word.start - seg_start + seg_offset`.

---

## Tesseract + additional tools (OCR stage cheat-sheet)

| Situation | Primary | Add-on / fallback | Key settings |
|---|---|---|---|
| Camcorder/VHS date-time stamp | Tesseract 5, `tessdata_best` | OpenCV template matching for fixed bitmap fonts | Fixed ROI, invert, 3x upscale, Otsu, `--psm 7`, whitelist `0123456789:./-`, regex, monotonic-time vote |
| Burned-in subtitles | videocr (Tesseract) for Latin scripts | video-subtitle-extractor (PaddleOCR) for CJK, stylised or large-scale jobs | Bottom-half/ROI crop, conf 65, similarity merge 90 |
| Signs, shopfronts, menus (travel) | EAST/DB detector + Tesseract on padded crops | PaddleOCR or EasyOCR (detector built in); Apple Vision on Mac | Pad boxes 5-10%, `--psm 7/8`, `-l eng+<local>`, gazetteer/GPS cross-check |
| Documents in shot (tickets, programmes, placards) | Tesseract `--psm 4/6` on a rectified crop | docTR (rotated boxes), PaddleOCR | Perspective-rectify via 4-point box, adaptive threshold |
| Slides and screen recordings | Tesseract `--psm 3`, `tessdata_best` | Paddle | Scene-change sampling, full frame |
| Text-free frame finding | DB/EAST/Paddle detector only | — | Box count = 0 (above a minimum height) |
| Hard but important frames | Google Cloud Vision `TEXT_DETECTION` | Gemini or Qwen3-VL ("transcribe exactly, don't correct") | Send only shortlisted frames; keep provenance |
| Everything | Frame sampling + ROI change gate + fuzzy dedupe | Two-engine agreement boosts confidence | Store text, conf, bbox, t, engine, model version |

**Merging:** OCR, Whisper words, VLM captions, CLIP vectors, GPS place names, faces and quality scores all hang off the same `(clip, shot, t_start, t_end)` row. Use FTS5 for exact strings, vector search for meaning, and reciprocal-rank fusion to combine them. See `ocr-cataloguing-use-cases-and-merged-index.md`.
