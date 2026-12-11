# EasyOCR: PyTorch scene-text OCR (CRAFT detector + CRNN recogniser)

- **Author:** Jaided AI, Apache-2.0
- **Source:** https://github.com/JaidedAI/EasyOCR
- **Type:** Library README
- **Why it is well regarded:** It installs with one pip command, includes **text detection** (CRAFT) so it handles natural-scene text (signs, shopfronts) far better than raw Tesseract, supports 80+ languages, and returns boxes with confidences.

## Usage
```python
import easyocr
reader = easyocr.Reader(["en", "it"], gpu=True)     # load once; weights auto-download to ~/.EasyOCR/model
for box, text, conf in reader.readtext("frame.jpg"):  # box = 4 corner points
    print(text, conf, box)
reader.readtext("frame.jpg", detail=0)               # strings only
```
```bash
easyocr -l en it -f frame.jpg --detail=1 --gpu=True
```
Input can be a path, a NumPy/OpenCV array, bytes or a URL.

## Architecture
- Detection: CRAFT (Clova AI).
- Recognition: CRNN (ResNet/VGG features, then LSTM, then CTC), adapted from deep-text-recognition-benchmark.

## Limitations
- No handwriting support. Not every language pair can share one Reader (English pairs with all of them).
- Model load is slow, so keep one Reader alive. The CPU path is slow; a GPU is recommended.
- The last listed release is 1.7.2 (Sept 2024), and issues older than 6 months are auto-closed. Maintenance is light.

## Where it fits
Use it as the **scene-text** engine (travel signs, menus on tables, shirt prints) next to Tesseract for clean overlays. Feed its boxes into the same dedupe and merge stage.
