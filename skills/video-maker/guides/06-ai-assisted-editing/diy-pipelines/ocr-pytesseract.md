# pytesseract: calling Tesseract from Python

- **Author:** Matthias Lee (madmaze) and contributors, Apache-2.0
- **Source:** https://github.com/madmaze/pytesseract
- **Type:** Library README
- **Why it is well regarded:** It is the de facto Python wrapper. Most video-OCR projects (videocr, PyImageSearch tutorials, timestamp extractors) use it.

## Install
```bash
sudo apt install tesseract-ocr        # engine must be on PATH as `tesseract`
pip install pytesseract
```
If the engine isn't on PATH: `pytesseract.pytesseract.tesseract_cmd = "/opt/tesseract/bin/tesseract"`.

## Functions
- `image_to_string`, `image_to_data` (boxes + conf + line numbers; Tesseract 3.05+), `image_to_boxes` (character boxes), `image_to_osd`, `image_to_pdf_or_hocr(extension="pdf"|"hocr")`, `image_to_alto_xml`, `get_languages`, `get_tesseract_version`, `run_and_get_multiple_output(img, extensions=["txt","box"])`.
- Parameters: `lang="eng+ita"`, `config="--oem 1 --psm 7 -c ..."`, `timeout=2` (seconds; raises `RuntimeError` on expiry), `output_type=pytesseract.Output.DICT`.
- Passing a **file path** instead of an image skips pytesseract's own conversion and temp file.
- OpenCV images are BGR. Convert them first (`cv2.cvtColor(img, cv2.COLOR_BGR2RGB)`). For grayscale or binary arrays, pass them directly.
- For "Error opening data file", add `--tessdata-dir "<path>"` to `config`.

## Word boxes with confidence filtering (pipeline-ready)
```python
import pytesseract
from pytesseract import Output
def ocr_words(img, lang="eng", psm=11, min_conf=60):
    d = pytesseract.image_to_data(img, lang=lang, config=f"--oem 1 --psm {psm}",
                                  output_type=Output.DICT, timeout=10)
    words = []
    for i, txt in enumerate(d["text"]):
        conf = float(d["conf"][i])
        if txt.strip() and conf >= min_conf:
            words.append(dict(text=txt, conf=conf, x=d["left"][i], y=d["top"][i],
                              w=d["width"][i], h=d["height"][i],
                              line=(d["block_num"][i], d["par_num"][i], d["line_num"][i])))
    return words
```
Group by `line` to rebuild lines. Store boxes normalised by frame size so they survive rescaling.

## Tips
- Use `timeout` in batch jobs. Pathological frames can make Tesseract spin.
- Subprocess overhead adds up over thousands of calls. Use `tesserocr` (C API bindings) or batch lists for large archives.
