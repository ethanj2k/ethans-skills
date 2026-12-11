# Preprocessing video frames for Tesseract (grayscale, upscale, threshold, denoise, deskew, ROI, invert)

- **Sources:**
  - Tesseract ImproveQuality: https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html
  - "Optimize Tesseract OCR for Video Frame Text Extraction": https://www.technetexperts.com/tesseract-ocr-video-accuracy/
  - PyImageSearch, "OpenCV OCR and text recognition with Tesseract": https://pyimagesearch.com/2018/09/17/opencv-ocr-and-text-recognition-with-tesseract/
  - Alex Cummaudo's VHS timestamp write-up (see `ocr-vhs-camcorder-date-stamps.md`)
- **Type:** Synthesis of official guidance and practitioner tutorials
- **Why it matters:** Video frames are low resolution, compressed (blocking, ringing), often have light-on-dark or outlined text, and are taken at angles. Out of the box Tesseract performs badly on them. Preprocessing is usually the biggest single accuracy gain.

## Recommended chain (per cropped text region)
```python
import cv2, numpy as np
def prep_for_tesseract(crop_bgr, upscale=3, invert="auto", method="otsu"):
    g = cv2.cvtColor(crop_bgr, cv2.COLOR_BGR2GRAY)                         # 1 grayscale
    g = cv2.resize(g, None, fx=upscale, fy=upscale, interpolation=cv2.INTER_CUBIC)  # 2 upscale 2-4x
    g = cv2.GaussianBlur(g, (3, 3), 0)                                     # 3 mild denoise (not sharpen)
    if method == "otsu":                                                   # 4 binarise
        _, b = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    else:  # uneven lighting (signs in sun/shade)
        b = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                  cv2.THRESH_BINARY, 31, 10)
    if invert == "auto":                                                   # 5 dark text on light bg
        invert = (b > 0).mean() < 0.5          # mostly black -> text likely light-on-dark
    if invert:
        b = cv2.bitwise_not(b)
    b = cv2.morphologyEx(b, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))     # 6 remove specks
    b = cv2.copyMakeBorder(b, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value=255)  # 7 white margin
    return b
```
Notes on each step:
- **Upscale 3x** with cubic interpolation (technetexperts). They warn that upscaling alone can amplify blocking, which is why the mild blur follows.
- **Don't sharpen.** It adds high-frequency noise. Video sharpening "halos" already cause 0/8 and `/`/7 confusion.
- **Otsu** works for uniform overlays (subtitles, date stamps). Use **adaptive or Sauvola** for real-world signs with gradients. Tesseract 5 also has `-c thresholding_method=` (Adaptive Otsu/Sauvola).
- **Invert** light-on-dark text. The tessdoc advice for 4.x is dark text on light.
- **Border:** about 10 px of white, per tessdoc.
- **Colour tricks:** for yellow subtitles or white-with-black-outline text, threshold on a colour channel or the HSV V channel instead of plain gray. For the outline case, isolate the near-white pixels and drop the outline.

## ROI cropping (most important for video)
- **Fixed overlays** (camcorder date stamps, subtitles, scoreboards, lower-thirds) never move, so hard-code the crop once per source. Cummaudo used x=80, y=460, w=250, h=50 on a 720x576 capture. videocr crops the **bottom half** by default.
- **Natural-scene text:** detect boxes first (EAST/DB/PaddleOCR detector), pad each box by 5-10% (PyImageSearch showed tight boxes misreading "CAPUTO'S"), then OCR each crop with `--psm 7` or `8`.

## Deskew
```python
coords = np.column_stack(np.where(b == 0))          # text pixels (black)
angle = cv2.minAreaRect(coords)[-1]
angle = -(90 + angle) if angle < -45 else -angle    # convention differs across OpenCV versions; verify
M = cv2.getRotationMatrix2D((b.shape[1]/2, b.shape[0]/2), angle, 1.0)
b = cv2.warpAffine(b, M, b.shape[::-1], flags=cv2.INTER_CUBIC, borderValue=255)
```
For perspective (a sign photographed at an angle), use the detector's 4-point box and `cv2.getPerspectiveTransform` (OpenCV's text-spotting sample calls this `fourPointsTransform`).

## Tesseract config to match the crop
- One line (timestamp, sign line): `--oem 1 --psm 7`. Single word box: `--psm 8`. Multi-line subtitle block: `--psm 6`. Whole frame with scattered text: `--psm 11`.
- Constrained strings: `-c tessedit_char_whitelist=0123456789:/.-` **plus** a regex check and dictionaries off.

## Validate with known structure
- Regex the expected format (dates, times, plates).
- Temporal consistency (technetexperts): a clock overlay must not go backwards or jump more than one second between 1 Hz samples. Correct with neighbours or a moving vote.
- Common confusions to auto-fix in numeric fields: O/0, l/I/1, S/5, B/8, `/` read as 7 or 1.
