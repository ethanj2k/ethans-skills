# videocr: burned-in subtitle extraction with Tesseract

- **Author:** apm1467 (GitHub), MIT
- **Source:** https://github.com/apm1467/videocr
- **Type:** Small Python library
- **Why it is useful:** It is the simplest Tesseract-based video-OCR reference: sample frames, crop, OCR, filter by confidence, merge similar lines, write SRT. Its two thresholds are a good template for any subtitle or caption extractor.

## Usage
```python
from videocr import get_subtitles, save_subtitles_to_file
if __name__ == "__main__":          # mandatory on Windows (multiprocessing)
    print(get_subtitles("clip.mp4", lang="chi_sim+eng", time_start="0:00", time_end="",
                        conf_threshold=65, sim_threshold=90, use_fullframe=False))
    save_subtitles_to_file("clip.mp4", file_path="clip.srt", lang="eng")
```
- `lang`: a Tesseract code, a script name (`HanS`), or a `+` combination. Language data is auto-downloaded to `~/tessdata`.
- `conf_threshold=65`: words below this are dropped. Lower it if words go missing, raise it if junk appears.
- `sim_threshold=90`: lines with a Levenshtein ratio above this are merged into one subtitle. Lower it if you see duplicates.
- `use_fullframe=False`: by default only the **bottom half** of the frame is OCR'd.
- `time_start`/`time_end` process a window but keep full-video timestamps.

## Performance and limitations
- CPU-bound. The author reports about 3 minutes for a 20 s clip on a dual-core laptop, scaling with cores.
- No explicit preprocessing controls. Light-on-dark subtitles depend on Tesseract's handling, so crop and invert yourself for better results.
- Low maintenance activity: no releases, open issues and PRs. Treat it as a reference design, or fork it to add ROI change-gating and preprocessing.
