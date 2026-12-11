# Google Cloud Vision OCR (TEXT_DETECTION vs DOCUMENT_TEXT_DETECTION)

- **Author:** Google Cloud
- **Source:** https://docs.cloud.google.com/vision/docs/ocr (formerly cloud.google.com/vision/docs/ocr)
- **Type:** Official API documentation
- **Why it is well regarded:** It is a long-standing, high-accuracy hosted OCR with automatic language detection and robust scene-text reading. Useful as the "hard cases" tier when local OCR fails on important frames.

## Feature types
- `TEXT_DETECTION`: general images, e.g. street and traffic signs. Returns the full string plus per-word boxes.
- `DOCUMENT_TEXT_DETECTION`: dense text and documents, handwriting, PDF/TIFF. Returns a page > block > paragraph > word > symbol hierarchy with breaks.

## Request essentials
```bash
gcloud ml vision detect-text ./frame.jpg
```
```python
from google.cloud import vision
client = vision.ImageAnnotatorClient()     # EU-only: client_options={"api_endpoint": "eu-vision.googleapis.com"}
resp = client.text_detection(image=vision.Image(content=open("frame.jpg", "rb").read()))
full = resp.text_annotations[0].description if resp.text_annotations else ""
words = [(a.description, [(v.x, v.y) for v in a.bounding_poly.vertices]) for a in resp.text_annotations[1:]]
if resp.error.message: raise RuntimeError(resp.error.message)
```
- `imageContext.languageHints`: usually leave it empty, since auto-detect works and a wrong hint can hurt. BCP-47 codes, e.g. `en-t-i0-handwrit` for handwriting.
- Response: `textAnnotations[0]` holds the whole text and locale. Later entries are single words with `boundingPoly`. **Zero coordinates are omitted from JSON**, so treat missing x or y as 0.
- Offline batch: up to 2000 images per async request, with results written to Cloud Storage. There are regional endpoints for OCR (us/eu).

## Use in a home-video pipeline
- Send **only shortlisted frames** (deduplicated, text-detected, one per text event) to keep cost and privacy exposure low.
- Use `TEXT_DETECTION` for signs and scenes, and `DOCUMENT_TEXT_DETECTION` for photographed menus or tickets.
- Don't rely on remote image URLs in production; host throttling can fail fetches. Upload bytes instead.
