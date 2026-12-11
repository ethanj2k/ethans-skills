# Tesseract: "Improving the quality of the output" (official tessdoc)

- **Author:** Tesseract OCR project maintainers
- **Source:** https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html
- **Type:** Official documentation
- **Why it is well regarded:** It is the maintainers' own checklist for bad OCR. Almost every Tesseract accuracy problem with video frames is one of the issues listed here: scale, binarisation, inversion, borders, alpha, wrong PSM, dictionary bias.

## Key guidance and how it applies to video frames
| Topic | Doc guidance | Video-frame translation |
|---|---|---|
| Retraining | "unlikely to help" unless the font or language is unusual | Fix the input first. Don't train |
| Scale | Works best at **at least 300 DPI** (links a test on optimal capital-letter height) | Video text is tiny. **Upscale crops 2-4x** (INTER_CUBIC) so letters are tens of pixels tall |
| Binarisation | Default is Otsu, which fails on uneven backgrounds. **5.0 added Adaptive Otsu and Sauvola** (`tesseract --print-parameters \| grep thresholding_`) | Signs in sunlight or shadow gradients: binarise yourself (adaptive or Sauvola), or set Tesseract's `thresholding_method` |
| Inverted text | For 4.x, provide **dark text on a light background** | Subtitles, camcorder date stamps and night signs are light-on-dark, so **invert** before OCR |
| Noise | Noise that survives binarisation lowers accuracy | Light denoise (Gaussian 3x3, median, or `fastNlMeansDenoising`) on compressed frames |
| Dilation / erosion | Bold or bleeding strokes merge, thin strokes break | Morphological open or close on the binary crop |
| Rotation / skew | Skew "significantly" hurts line segmentation | Deskew tilted signs (minAreaRect angle) or use a rotated-box detector |
| Borders | Missing margin causes failures, while a huge background around one word causes an "empty page" | Crop to the text with about **10 px of white padding** (`-bordercolor White -border 10x10`) |
| Alpha | 4.x blends alpha onto white, which can wreck subtitle-style images | Flatten or remove alpha yourself before OCR |
| Dictionaries | Tuned for sentences. For codes, set `load_system_dawg=0` and `load_freq_dawg=0` | Timestamps, plates, flight numbers: disable dictionaries and use a whitelist or regex |
| Debugging | `-c tessedit_write_images=true` writes `tessinput.tif` (what Tesseract actually saw) | Always inspect this when results are garbage |

## Page segmentation modes (`--psm`)
| PSM | Meaning | Video use |
|---|---|---|
| 0 | OSD only | Detect rotation or script |
| 1 | Auto + OSD | |
| 3 | Fully automatic, no OSD (**default**) | Full frames with lots of text (menus, posters) |
| 4 | Single column, variable sizes | Menus, boards |
| 6 | Single uniform block | Cropped subtitle area (multi-line) |
| 7 | **Single text line** | Cropped timestamp, a single sign line, a lower-third |
| 8 | Single word | Detector-cropped word boxes |
| 10 | Single character | |
| 11 | **Sparse text, any order** | Whole natural-scene frames (street scenes) |
| 12 | Sparse + OSD | |
| 13 | Raw line, bypassing Tesseract-specific hacks | Odd fonts on a single line |

## Tools the page points to
Leptonica (internal), OpenCV, ImageMagick, unpaper, ScanTailor Advanced, ImageJ auto-threshold, scikit-image thresholding. Example scripts: OpenCV deskew, Fred's TEXTCLEANER, crop_morphology.py, noteshrink, page_dewarp.

## Limitations
- The doc targets scanned pages. For natural-scene text (signs in street footage), Tesseract's layout analysis is the weak link. **Detect text regions first** (EAST/DB) and OCR the crops (see `ocr-scene-text-detection-east-db.md`).
