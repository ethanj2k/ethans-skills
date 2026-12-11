# PaddleOCR (PP-OCRv5/v6, PaddleOCR-VL): high-accuracy multilingual OCR toolkit

- **Author:** PaddlePaddle / Baidu, Apache-2.0
- **Sources:** https://github.com/PaddlePaddle/PaddleOCR (README; 3.7.0 released 2026-06) ; pipeline docs https://www.paddleocr.ai/latest/en/version3.x/pipeline_usage/OCR.html
- **Type:** Library + docs
- **Why it is well regarded:** It has some of the strongest open OCR models: detection + recognition, 100+ languages in total, and server, mobile and edge model sizes. It is the engine behind tools like video-subtitle-extractor and is especially good on small, pixelated and CJK text.

## Install and run
```bash
pip install paddleocr            # + a PaddlePaddle build for the default paddle_static engine
paddleocr ocr -i frame.png --use_doc_orientation_classify False --use_doc_unwarping False \
  --use_textline_orientation False --save_path ./out --device gpu:0
paddleocr ocr -i frame.png --ocr_version PP-OCRv4        # pin a model generation
# alternative backends: --engine onnxruntime | --engine transformers
```
```python
from paddleocr import PaddleOCR
ocr = PaddleOCR(use_doc_orientation_classify=False, use_doc_unwarping=False,
                use_textline_orientation=False, lang="en")
for res in ocr.predict("frame.png"):        # predict_iter() for large batches
    print(res["rec_texts"], res["rec_scores"])    # also rec_polys / rec_boxes
    res.save_to_json("out")
```
Turn off the document-only stages (orientation classifier, unwarping) for video frames. They cost time and are meant for scanned pages.

## Key thresholds (documented defaults)
- `text_det_thresh` 0.3 (pixel is text), `text_det_box_thresh` 0.6 (box kept), `text_rec_score_thresh` 0.0 (no filtering, so **set about 0.5-0.7** for catalogue use).
- `limit_side_len` and `unclip_ratio` defaults differ between the parameter table and the sample output. Set them explicitly.

## Models
- PP-OCRv6 (default in 3.7): medium (server; det Hmean 86.2, rec 83.2), small (mobile), tiny (edge; 1.9/4.4 MB). These cover 50 languages per model.
- PP-OCRv5 server and mobile also exist, with language-specific mobile recognisers (en, latin, korean, arabic...).
- PaddleOCR-VL (0.9B VLM) handles document parsing (tables, formulas, charts). It is overkill for frame OCR, but useful for photographed menus and brochures.

## Notes
- The GitHub README claims PP-OCRv6 beats very large VLMs on OCR benchmarks. Treat vendor benchmark claims as indicative and test on your own frames.
- Heavier install than Tesseract. ONNX Runtime is a lighter deployment path.
