# video-subtitle-extractor (VSE): hard-subtitle extraction with deep OCR

- **Author:** YaoFANGUK (GitHub), Apache-2.0
- **Source:** https://github.com/YaoFANGUK/video-subtitle-extractor
- **Type:** Open-source GUI/CLI application
- **Why it is well regarded:** It is the most popular local tool for turning burned-in subtitles into SRT/TXT. It runs on PaddlePaddle OCR models, works offline with no cloud OCR, supports 87 languages, removes duplicate lines, and pairs with **video-subtitle-remover** (same author) to inpaint subtitles or watermarks out of the video.

## How it works
- Extracts keyframes, locates text, filters out text outside the subtitle area (adjustable in the GUI), recognises it, de-duplicates lines, and writes SRT.
- Modes:
  - **Fast**: light model; may miss a few lines and have typos.
  - **Auto**: light model on CPU, large model on GPU.
  - **Accurate**: large model on every frame; misses nothing but is very slow.
  - Fast and Auto use VideoSubFinder for subtitle-frame detection. Start with Fast or Auto.
- `backend/configs/typoMap.json` rewrites or deletes recurring strings (channel logos, watermarks).

## Run
```bash
python gui.py                 # pick video, drag subtitle box, Run (batch = same resolution + area)
python ./backend/main.py      # CLI
```
- Python 3.12+. Avoid non-ASCII characters and spaces in paths.
- GPU: CUDA 11.8 + cuDNN 8.6 recommended; DirectML on Windows (AMD/Intel/RTX 50); ONNX (macOS/ROCm) is untested.

## When to use it vs Tesseract
- Stylised, coloured or CJK subtitles on compressed video: VSE/PaddleOCR is far more accurate than Tesseract.
- Use its output as the "on-screen text" track in your catalogue, or to detect which clips already carry burned-in text (e.g. downloaded or shared clips) so you can avoid them or remove the text.
