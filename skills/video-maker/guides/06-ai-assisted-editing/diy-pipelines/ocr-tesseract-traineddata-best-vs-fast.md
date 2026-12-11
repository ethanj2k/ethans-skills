# Tesseract traineddata: tessdata vs tessdata_best vs tessdata_fast, and language packs

- **Author:** Tesseract OCR project
- **Source:** https://tesseract-ocr.github.io/tessdoc/Data-Files.html
- **Type:** Official documentation
- **Why it matters:** Model choice is the cheapest accuracy lever. Linux distros ship **fast** models by default, so many people never realise **best** exists.

| Set | Model | Speed | Accuracy | Legacy `--oem 0` | Fine-tunable |
|---|---|---|---|---|---|
| `tessdata_fast` | Integer LSTM, smaller net | Fastest | Lowest | No | No |
| `tessdata_best` | Float LSTM | Slowest | Highest | No | **Yes** (only base for fine-tuning) |
| `tessdata` | Legacy + integerised best LSTM | Middle | "Slightly less accurate than tessdata-best" | **Yes** | No |

- The docs say "most users will want tessdata_fast". Choose best when you'll trade a lot of speed for a little accuracy.
- **For a video pipeline:** OCR only a few frames per shot, after deduplication, and run `tessdata_best`. The frame count is small, so the slowdown is affordable and the accuracy gain on low-quality text is worth it.

## Installing
```bash
# Debian/Ubuntu: fast models per language
sudo apt install tesseract-ocr tesseract-ocr-eng tesseract-ocr-fra tesseract-ocr-ita
# best models: download <lang>.traineddata from github.com/tesseract-ocr/tessdata_best into a dir, then
tesseract frame.png - --tessdata-dir ~/tessdata_best -l eng+ita
```

## Language codes
- ISO 639-2 style three-letter codes: `eng`, `deu`, `fra`, `spa`, `ita`, `jpn`. Script variants: `chi_sim`, `chi_tra`, `srp_latn`, `aze_cyrl`. Historical: `frk` (Fraktur), `ita_old`.
- Special files: `osd` (orientation/script detection, needed for `--psm 0/1/12`) and `equ`.
- Travel tip: add the destination language(s) to `-l` (e.g. `eng+ita`) so accented place names on signs come out right. Keep the list short, because every extra language slows OCR and can increase confusion.
