# Tesseract command line: languages, --oem, --psm, -c variables and TSV/hOCR output

- **Author:** Tesseract OCR project
- **Source:** https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html (plus the ImproveQuality page for the PSM table)
- **Type:** Official documentation
- **Why it is well regarded:** It is the authoritative usage reference. **TSV and hOCR outputs** are what make Tesseract usable in a pipeline: word boxes plus confidences let you filter junk and localise text in the frame.

## Basics
```bash
tesseract frame.png out                 # -> out.txt (eng, psm 3)
tesseract frame.png - -l eng            # print to stdout
tesseract --list-langs
tesseract --tessdata-dir /usr/share/tesseract-ocr/5/tessdata frame.png - -l eng
```
- `TESSDATA_PREFIX` points at the tessdata directory's parent (or at tessdata itself, depending on version and packaging).
- Languages: `-l eng+deu` (order affects speed and output), or script models `-l script/Latin`.

## Engine (`--oem`)
- `--oem 1` = LSTM (neural; use this). `--oem 0` = legacy, which only works with the `tessdata` repo models, not `_best` or `_fast`. `--oem 3` = default/auto.

## Output configs (append to the command)
```bash
tesseract crop.png out --psm 7 tsv     # out.tsv
tesseract frame.png out hocr           # out.hocr (XHTML, bbox + x_wconf)
tesseract frame.png out pdf            # searchable PDF
tesseract frame.png out --psm 11 tsv txt   # several outputs at once
tesseract frame.png out quiet          # suppress "Estimating resolution" chatter
```
**TSV columns:** `level page_num block_num par_num line_num word_num left top width height conf text`.
- `level` 5 = word. `conf` is 0-100, or -1 for non-word rows.
- Group by `(block_num, par_num, line_num)` to rebuild lines with boxes.

## -c variables commonly used for video
```bash
-c preserve_interword_spaces=1
-c tessedit_char_whitelist=0123456789:/.-     # timestamps (whitelist support under LSTM has varied by version; validate with regex anyway)
-c load_system_dawg=0 -c load_freq_dawg=0     # non-dictionary strings
-c thresholding_method=2                      # Sauvola in 5.x (confirm via --print-parameters)
-c tessedit_write_images=true                 # debug: dumps tessinput.tif
```

## Batch tip
Tesseract accepts a text file listing image paths as its input (one per line), which saves process start-up costs. pytesseract also adds per-call overhead, so for thousands of frames prefer the batch list or the C API (tesserocr).
