# Blur detection with the variance of the Laplacian

- **Author:** Adrian Rosebrock (PyImageSearch), 2015
- **Source:** https://pyimagesearch.com/2015/09/07/blur-detection-with-opencv/ ; method from Pech-Pacheco et al. (ICPR 2000), surveyed in Pertuz et al. 2013 ("Analysis of focus measure operators for shape-from-focus")
- **Type:** Tutorial + academic references
- **Why it is well regarded:** It is a one-line, fast, training-free focus measure that has become the standard first filter for rejecting soft or motion-blurred frames and choosing sharp thumbnails.

## Method
Convolve the grayscale image with the 3x3 Laplacian (second derivative, which responds to edges) and take the variance. Sharp images have many strong edges and high variance. Blurry images have low variance.
```python
import cv2
def sharpness(img_bgr):
    g = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    return cv2.Laplacian(g, cv2.CV_64F).var()
```
The tutorial labels an image "Blurry" if `sharpness < 100`. Its examples: 83 and 64 were blurry, about 1004 was sharp.

## Making it work on video
- **Normalise resolution:** resize frames to a fixed width (e.g. 640 px) first. The variance depends on scale, noise and content.
- **Use relative thresholds:** compute sharpness for all sampled frames in a shot or in the whole trip. Flag frames below the 20th percentile, or below 0.5x the shot median. The author notes the method works best when you know the acceptable range and look for **outliers**.
- **Centre-weight or use a grid:** shallow depth of field (bokeh) gives low global variance even when the subject is sharp. Take the max over a 3x3 grid of tiles, or score just a face or subject box.
- **Noise inflates the score:** high-ISO night footage reads as "sharp". A light Gaussian blur before the Laplacian, or the ffmpeg `blurdetect` filter (edge-width based), is more robust.
- **Thumbnail picking:** within each shot, choose the frame with the highest sharpness (after excluding motion peaks) as the representative frame for CLIP, VLM captions and OCR.

## Limitations
- The threshold is domain-specific. The author calls 100 "quite subjective to the contents of the image(s)".
- Featureless scenes (sky, fog, snow) score low even when in focus.
- (The article's prose has small errors: `--thresh` vs `--threshold`, and "exceeds" vs "below". The code is correct.)
