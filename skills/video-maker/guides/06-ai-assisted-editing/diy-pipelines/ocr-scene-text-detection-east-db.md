# Scene-text detection before Tesseract: OpenCV EAST and DB (DBNet) detectors

- **Sources:**
  - Adrian Rosebrock, "OpenCV OCR and text recognition with Tesseract" (PyImageSearch, 2018, updated 2021): https://pyimagesearch.com/2018/09/17/opencv-ocr-and-text-recognition-with-tesseract/
  - OpenCV tutorial "High Level API: TextDetectionModel and TextRecognitionModel" (Wenqing Zhang; OpenCV >= 4.5): https://docs.opencv.org/4.x/d4/d43/tutorial_dnn_text_spotting.html (source: `doc/tutorials/dnn/dnn_text_spotting/dnn_text_spotting.markdown` in opencv/opencv)
- **Type:** Tutorial + official OpenCV docs
- **Why it matters:** Tesseract's layout analysis is built for documents. On street scenes, menus on tables or signs in the background it either finds nothing or returns junk. The standard fix is a **text detector to find word or line boxes, then Tesseract on each padded crop**.

## EAST + Tesseract (PyImageSearch recipe)
- Model: `frozen_east_text_detection.pb`. Input resized to multiples of 32 (default **320x320**, aspect ignored, with rW/rH ratios to map back).
- `blobFromImage(img, 1.0, (W,H), (123.68, 116.78, 103.94), swapRB=True, crop=False)`.
- Outputs: `feature_fusion/Conv_7/Sigmoid` (scores) and `feature_fusion/concat_3` (geometry).
- `min_confidence=0.5`, then non-max suppression (the author used `imutils` NMS because OpenCV's `NMSBoxes` was unreliable in Python at the time).
- **Pad ROIs by 5-10%** (`--padding 0.05`). Without padding, "CAPUTO'S" became "CAPTITO".
- Tesseract per ROI: `-l eng --oem 1 --psm 7`.

## OpenCV high-level API (DB or EAST) - parameters from the official tutorial
```python
import cv2
# DB (better for arbitrary shapes; English+Chinese with TD500 weights)
det = cv2.dnn_TextDetectionModel_DB("DB_TD500_resnet50.onnx")
det.setBinaryThreshold(0.3).setPolygonThreshold(0.5).setMaxCandidates(200).setUnclipRatio(2.0)
det.setInputParams(1.0/255.0, (736, 736), (122.67891434, 116.66876762, 104.00698793))
quads, scores = det.detect(frame)          # 4-point quadrangles

# EAST via the same API
east = cv2.dnn_TextDetectionModel_EAST("frozen_east_text_detection.pb")
east.setConfidenceThreshold(0.5).setNMSThreshold(0.4)
east.setInputParams(1.0, (320, 320), (123.68, 116.78, 103.94), True)
```
- Pretrained DB weights: `DB_IC15_resnet50/18.onnx` (English only, ICDAR2015; recommended input **736x1280**) and `DB_TD500_resnet50/18.onnx` (English + Chinese; input **736x736**).
- `detectTextRectangles()` returns `RotatedRect`s. Rectify each quad with a 4-point perspective transform before recognition (`fourPointsTransform` in the sample).
- OpenCV also ships a CRNN `TextRecognitionModel` (`crnn.onnx` 36-class, `crnn_cs.onnx` 94-class, `crnn_cs_CN.onnx`). These are an alternative to Tesseract for short words, set up with `setDecodeType("CTC-greedy")`, a vocabulary file, and input 100x32 at scale 1/127.5 with mean 127.5.

## Practical pipeline for footage
1. Sample frames (see `ocr-frame-sampling-and-dedup.md`) and downscale the detector input (736 px long side is plenty).
2. Run DB or EAST and keep boxes with score at least 0.5 and height at least about 1.5% of the frame height (tiny text won't OCR anyway).
3. Rectify, pad 8%, upscale 3x, preprocess, then Tesseract `--psm 7`.
4. Filter by word confidence (around 60+) and a dictionary or gazetteer for place names.

## Limitations
- EAST produces horizontal boxes in the PyImageSearch code (the angle is computed but unused). It is weak on curved text.
- The DB weights in the tutorial are trained on ICDAR2015/TD500. Non-Latin scripts beyond Chinese need other models.
- If you're installing a detector anyway, **PaddleOCR or EasyOCR give detection + recognition in one package**, and their recognisers usually beat Tesseract on scene text. Keep Tesseract for clean overlays, documents and controllable crops.
