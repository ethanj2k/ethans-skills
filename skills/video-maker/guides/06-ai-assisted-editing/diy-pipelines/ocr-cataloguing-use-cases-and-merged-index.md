# OCR for travel, family and wedding cataloguing, merged with Whisper transcripts and CLIP tags

- **Sources this builds on:**
  - Tesseract docs (tessdoc) and pytesseract
  - ffmpeg select/scdet/mpdecimate docs
  - videocr (confidence and similarity thresholds)
  - video-subtitle-extractor
  - Cummaudo's VHS date-stamp write-up
  - OpenCLIP (embeddings)
  - faster-whisper/WhisperX (word timestamps)
  - exiftool (GPS)
  - OdakK/video_editor_agent ("timeline atoms" + SQLite FTS5 + embeddings design)
  - LAVE (language as the interface between footage and the LLM)
- **Type:** Applied design guide (synthesis with original schema and code)

## Use cases
| Use case | What to OCR | Engine and settings | What you get |
|---|---|---|---|
| **Place tagging (travel)** | Station names, road signs, shopfronts, menus, museum placards, boarding passes | Scene-text detector + Paddle/EasyOCR/Apple Vision, or EAST + Tesseract `--psm 7`; `-l eng+<local language>` | Searchable place and venue names. Cross-check against a GPS reverse-geocode from exiftool, and keep a token only if it fuzzy-matches a nearby place name (gazetteer filter) |
| **Old tapes (VHS/Hi8/MiniDV)** | Burned-in date/time stamp | Fixed ROI, invert, upscale, Tesseract `--psm 7` + whitelist + regex + temporal vote | Real recording dates, session boundaries for splitting, `creation_time` written back |
| **Burned-in subtitles / on-screen text** | Bottom-third ROI, title cards | videocr / VSE, or ROI-gated Tesseract | Text track per clip, SRT; know which clips carry text before reusing them |
| **Find text-free frames** | Every candidate thumbnail or B-roll shot | Detector only (DB/EAST/Paddle det) - count boxes above a minimum height | `has_text=false` flag for clean B-roll, title backgrounds and thumbnails |
| **Wedding** | Programme, signage ("Welcome to Sam & Alex's wedding"), cake toppers, place cards, venue name | Scene-text OCR on the 1-3 best frames per shot | Names and venue in the index; chapter titles for free |
| **Screen recordings / slides** | Whole frame on scene change | Tesseract `--psm 3` or `4`, `tessdata_best` | Full-text search of slides; chapter markers at slide changes |
| **Sports and events** | Scoreboards, bib numbers, jersey numbers | Fixed ROI + digits whitelist; detector + crop for bibs | Highlight anchors (score changes) and "find my kid's number 7" |

## Unified per-shot index (one row per shot or "timeline atom")
```json
{
  "clip": "2026-07-14_GX010123.MP4", "shot": 17, "t_start": 84.2, "t_end": 96.9,
  "created_utc": "2026-07-14T07:42:10Z", "gps": [40.6331, 14.6029], "place_rgeo": "Amalfi, IT",
  "transcript": "look at the boats down there ...", "speakers": ["S0"],
  "caption_vlm": "aerial view of a harbour with small boats, two people at a railing",
  "ocr": [{"text": "SPIAGGIA GRANDE", "conf": 91, "t": 88.0, "bbox": [0.41,0.12,0.22,0.05], "engine": "paddle-v6"}],
  "has_text": true, "clip_tags": {"harbour": 0.31, "sunset": 0.27},
  "shake_rms": 0.004, "blur_lapvar_rel": 1.12, "audio_rms_db": -28.5,
  "faces": ["cluster_03"], "highlight_score": null,
  "emb_image": "faiss:12345", "emb_text": "faiss:98765"
}
```

## Search design
- **Lexical:** an SQLite FTS5 table over `transcript || ocr_text || caption_vlm || place_rgeo`. This handles exact strings (names, numbers, "Spiaggia").
- **Semantic, visual:** CLIP/SigLIP image vectors (per shot mean plus per-frame vectors) queried with text embeddings.
- **Semantic, text:** sentence embeddings over the concatenated text fields.
- **Fusion:** reciprocal-rank fusion of the three result lists. Then filter by metadata (date range, GPS radius, `has_text`, `shake_rms` below a limit, a face cluster).
- **OCR weighting:** OCR tokens are precise but noisy. Index only tokens with conf at or above your floor that are at least 3 characters long, and boost tokens confirmed by **two frames** (temporal vote) or **two engines**.

## Merging OCR with transcripts and CLIP for the LLM editor
Render each shot as one compact line the editing LLM can read (as in video-use / LAVE):
```
[GX010123 s17 84.2-96.9 | 2026-07-14 Amalfi] said:"look at the boats down there" saw:"aerial harbour, boats" text:"SPIAGGIA GRANDE" faces:3 shake:low blur:ok
```
The LLM selects by ID. Deterministic code converts IDs to frame-accurate cuts.

## Minimal OCR stage (Tesseract-first, with escalation)
```python
def ocr_shot(frames):                         # 1-3 sharpest frames + scene-change frames for the shot
    events = []
    for t, img in frames:
        boxes = detect_text_boxes(img)        # DB/EAST/Paddle detector; [] => text-free
        if not boxes:
            continue
        for b in boxes:
            crop = prep_for_tesseract(pad(img, b, 0.08))
            for w in ocr_words(crop, lang="eng+ita", psm=7, min_conf=60):
                events.append((t, w["text"], w["conf"], b))
    runs = merge_runs([(t, txt, c) for t, txt, c, _ in events])   # dedupe flicker
    if important(runs) and low_confidence(runs):
        runs = escalate_to_vlm_or_cloud(frames)                     # rare
    return runs
```
(`prep_for_tesseract`, `ocr_words` and `merge_runs` are defined in `ocr-video-frame-preprocessing.md`, `ocr-pytesseract.md` and `ocr-frame-sampling-and-dedup.md`.)

## Privacy note
Signs and documents in family footage can contain addresses, names and ticket barcodes. Keep OCR local by default, and send only explicitly chosen frames to cloud OCR or VLMs.
