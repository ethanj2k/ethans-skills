# Reading burned-in camcorder / VHS date stamps with OpenCV + Tesseract

- **Author:** Alex Cummaudo, "Using computer vision to extract VHS timestamps in under 40 lines of code" (LinkedIn, June 2020)
- **Source:** https://www.linkedin.com/pulse/using-computer-vision-extract-vhs-timestamps-under-40-alex-cummaudo
- **Supplementary:** https://www.technetexperts.com/tesseract-ocr-video-accuracy/ (preprocessing, whitelist, temporal checks); Wikipedia "Burnt-in timecode" for background
- **Type:** Engineer write-up (the code is in the author's gist; the snippet below is a reconstruction from the prose)
- **Why it is useful:** It is a real-world use of this exact technique on about 30 three-hour family tapes: find where each day starts so digitised tapes can be split and dated.

## Method
1. `cv2.VideoCapture` the digitised tape. Sample **one frame every 5 s** (`frame_num % (fps*5) == 0`).
2. Crop the fixed stamp area. On his captures: **x=80, y=460, w=250, h=50** (slice `frame[y:y+h, x:x+w]`).
3. Convert to grayscale, then a fixed binary threshold **127/255** ("may need some playing around with").
4. `pytesseract.image_to_string(bw, config="--psm 7 digits")` (single line, digits-only outputbase).
5. Validate with a regex for `DD.MM.YYYY`, years 198x-199x, and print the matched date with its video position. The extended version writes CSV with hh:mm:ss positions for splicing.

## Reconstructed core
```python
x, y, w, h = 80, 460, 250, 50
pat = re.compile(r"[123]?\d\.1?\d\.19[89]\d")
crop = cv2.cvtColor(frame[y:y+h, x:x+w], cv2.COLOR_BGR2GRAY)
_, bw = cv2.threshold(crop, 127, 255, cv2.THRESH_BINARY)
m = pat.search(pytesseract.image_to_string(bw, config="--psm 7 digits"))
```

## Making it robust (my additions, grounded in the supplementary sources)
- **Invert** if the stamp is light on a dark background, and **upscale 3x** before thresholding. Camcorder stamps are often only about 15 px tall.
- If the stamp sits on busy video, isolate the stamp colour (stamps are usually pure white or yellow): threshold on HSV value and saturation instead of gray.
- Whitelist plus regex: `-c tessedit_char_whitelist=0123456789:./- ` and patterns for both date (`\d{1,2}[./]\d{1,2}[./]\d{2,4}`) and time (`\d{1,2}:\d{2}(:\d{2})?`), plus AM/PM variants for US camcorders.
- **Temporal sanity:** time must increase monotonically within a recording and jump only at recording breaks. Reject readings that go backwards or advance faster than real time, and fix single misreads from neighbours (majority vote over a 3-5 sample window).
- **Common confusions:** 0/8, `/` read as 7 or 1, O/0, S/5, B/8, l/1. Auto-correct them inside numeric fields.
- **Segment detection:** a date change, or a time discontinuity larger than the sampling interval, marks a new recording session. Combine this with PySceneDetect or `freezedetect`/blue-screen detection on the tape to split cleanly.
- **Write it back:** set `creation_time` per split clip (`ffmpeg -metadata creation_time=...`) or with exiftool QuickTime date tags, so the archive sorts by real date.

## DV/MiniDV note
DV tapes record the date and time as **metadata in the DV stream**, so you may not need OCR at all if you capture over FireWire to DV AVI and read the recording date per frame. dvrescue (https://github.com/mipops/dvrescue, an archivists' DV-capture analysis tool with XML reports and `dvpackager` splitting) is worth checking for this. Its README confirms XML reports but not specifically the date field, so verify with `dvrescue -h` on your tapes. Analog VHS/Hi8 only has the burned-in overlay, so OCR is the only option.

## Limitations
The author calls it "not perfect", and the regex "not entirely robust". Not every sample yields a reading. Crop and threshold need per-camera tuning.
