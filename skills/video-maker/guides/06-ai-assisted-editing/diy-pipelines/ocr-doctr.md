# docTR: PyTorch two-stage OCR (DBNet/LinkNet/FAST + CRNN/PARSeq/ViTSTR...)

- **Author:** Mindee (now maintained by t2k GmbH), Apache-2.0
- **Source:** https://github.com/mindee/doctr
- **Type:** Library README
- **Why it is well regarded:** It has a clean API, modern architectures and **rotated-box support**, and returns a structured Page > Block > Line > Word output with geometry and confidence. Several of its models (DBNet, PARSeq) come from scene-text research.

## Usage
```python
from doctr.io import DocumentFile
from doctr.models import ocr_predictor
model = ocr_predictor(det_arch="db_resnet50", reco_arch="crnn_vgg16_bn", pretrained=True,
                      assume_straight_pages=False)   # fit rotated boxes (tilted signs)
doc = DocumentFile.from_images(["f_000123.jpg", "f_000124.jpg"])
result = model(doc)
data = result.export()        # nested dict -> JSON (pages/blocks/lines/words with geometry, confidence)
```
- `pip install python-doctr` (Python 3.11+). Extras: `"python-doctr[viz,html,contrib]"`.
- Detection: DBNet, LinkNet, FAST. Recognition: CRNN, SAR, MASTER, ViTSTR, PARSeq, VIPTR.
- `assume_straight_pages=True` is fastest. `export_as_straight_boxes=True` converts rotated boxes back to axis-aligned.
- `detect_layout=True` adds layout regions (Title, Text, Table...).

## Where it fits
A strong local option for photographed documents in footage (tickets, menus, museum placards) and tilted text. For pure scene text, compare it against PaddleOCR on your own samples. The README frames docTR around documents and doesn't claim scene-text performance.
