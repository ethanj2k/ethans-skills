# Tesseract vs EasyOCR vs PaddleOCR vs docTR vs Apple Vision vs Google Cloud Vision vs vision LLMs: when to use each

- **Sources:** the individual guides in this folder, each built from the official README or docs:
  - `ocr-tesseract-*.md` (tessdoc)
  - `ocr-easyocr.md` (JaidedAI/EasyOCR)
  - `ocr-paddleocr.md` (PaddlePaddle/PaddleOCR + paddleocr.ai)
  - `ocr-doctr.md` (mindee/doctr)
  - `ocr-apple-vision.md` (developer.apple.com)
  - `ocr-google-cloud-vision.md` (docs.cloud.google.com/vision)
  - `gemini-video-understanding.md`, `qwen-vl-local-video-understanding.md`
  - The technetexperts article also lists template matching and cloud OCR as alternatives.
- **Type:** Decision guide (synthesis)

## Summary table
| Engine | Detects text regions? | Strength | Weakness | Runs |
|---|---|---|---|---|
| **Tesseract 5 (LSTM)** | Only document-style layout analysis | Clean overlays (date stamps, subtitles, lower-thirds), documents. Controllable (PSM, whitelist, dictionaries), TSV/hOCR boxes and confidences, tiny install, CPU | Natural-scene text, low-res, stylised fonts, light-on-dark without preprocessing | Local CPU |
| **EasyOCR** | Yes (CRAFT) | Scene text, 80+ languages, simple API | Slow on CPU, light maintenance | Local, GPU preferred |
| **PaddleOCR (PP-OCRv5/v6)** | Yes (DB) | Strongest open accuracy on scene, small and CJK text. Server/mobile/edge sizes | Heavier install (Paddle or ONNX) | Local CPU/GPU |
| **docTR** | Yes (DBNet/LinkNet/FAST) | Rotated boxes, structured export, documents in footage | Document-oriented | Local, PyTorch |
| **Apple Vision** | Yes | Excellent scene text, on-device and private, fast on Apple Silicon, language correction | macOS/iOS only | Local (Apple) |
| **Google Cloud Vision** | Yes | Very robust, automatic language detection, handwriting (DOCUMENT_TEXT_DETECTION) | Cost, upload privacy, network | Cloud |
| **Vision LLMs** (Gemini, Qwen3-VL, GPT, Claude) | Implicit | Reads text in context ("the restaurant name on the awning") and normalises it into structured JSON | Can hallucinate or "correct" text, coarse boxes, cost or VRAM | Cloud or local GPU |
| **OpenCV template matching** | n/a | Fixed bitmap fonts (one camcorder model's stamp): near-perfect once templated | Breaks on any font change | Local |

## Decision rules for a footage pipeline
1. **Fixed overlay with a known position and format** (camcorder date, burned-in timecode, subtitles you crop): use **Tesseract**. Crop, invert, upscale, `--psm 7`, whitelist and regex, then temporal voting. Use template matching if Tesseract keeps confusing digits.
2. **Burned-in subtitles at scale, or CJK:** use video-subtitle-extractor (PaddleOCR), or videocr with Tesseract for Latin scripts.
3. **Signs, shopfronts, menus in travel footage:** use **PaddleOCR or EasyOCR** (detector included), or **Apple Vision** on a Mac. If you must stay on Tesseract, add an **EAST/DB detector** in front and OCR padded crops.
4. **Documents in shot** (tickets, museum placards, wedding programmes): use docTR, Paddle, or Tesseract `--psm 3/4/6` on a rectified crop.
5. **Hard but important frames** (the one shot that names the village): escalate to Google Cloud Vision or a VLM, with a prompt like: "Transcribe exactly the visible text, do not translate or correct; return JSON [{text, approx_location}]".
6. **Ensemble:** where two engines agree (fuzzy ratio of 90 or more), trust the text. Where they disagree, keep both and lower the confidence, or ask a VLM to adjudicate using the crop.

## Practical defaults
- Confidence floors: Tesseract word conf at least 60. PaddleOCR `text_rec_score_thresh` around 0.6. EasyOCR conf around 0.4-0.5 (scales differ by engine, so calibrate on 50 hand-checked frames).
- Always store **engine, model version, conf, bbox and frame time** with each string so you can re-run or re-rank later.
