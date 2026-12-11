# Video stabilisation using point-feature matching in OpenCV (LearnOpenCV)

- **Author:** Abhishek Singh Thakur (LearnOpenCV / Satya Mallick's site). Published 2019, with a 2026 correction section for current OpenCV.
- **Source:** https://learnopencv.com/video-stabilization-using-point-feature-matching-in-opencv/
- **Type:** Tutorial with Python/C++ code
- **Why it is well regarded:** It is the most-cited from-scratch explanation of 2D stabilisation: track features, estimate per-frame rigid motion, smooth the trajectory, warp. The intermediate per-frame motion is exactly what you need for a **shake score**, even if you stabilise with vid.stab or Gyroflow.

## Method
1. For each consecutive frame pair (grayscale):
   - `cv2.goodFeaturesToTrack(prev, maxCorners=200, qualityLevel=0.01, minDistance=30, blockSize=3)`
   - `cv2.calcOpticalFlowPyrLK(prev, cur, pts, None)` and keep `status==1`
   - `cv2.estimateAffinePartial2D(prev_pts, cur_pts)` (replaces the removed `estimateRigidTransform`)
   - `dx = m[0,2]`, `dy = m[1,2]`, `da = arctan2(m[1,0], m[0,0])`
   - If there are fewer than 3 matches, or the result is empty or non-finite, reuse the last transform.
2. **Trajectory** = `np.cumsum(transforms, axis=0)`.
3. **Smooth** each of x, y, angle with a moving average, radius 50 frames by default (the update calls it "the tutorial default, not a universal optimum"), with edge padding.
4. **Corrected transforms** = `transforms + (smoothed - trajectory)`.
5. Warp each frame with the rotation+translation matrix, then **fixBorder**: scale 1.04 about the centre (`cv2.getRotationMatrix2D((w/2,h/2), 0, 1.04)`).

## Shake metric from the same data
```python
jitter = trajectory - smoothed_trajectory          # columns: x, y, angle
shake_px = np.sqrt(jitter[:,0]**2 + jitter[:,1]**2) / frame_width   # resolution-independent
score = np.percentile(shake_px, 90)   # per shot
```
`trajectory - smoothed` is the high-frequency camera motion: the part a viewer perceives as wobble.

## Limitations (original + 2026 additions)
- Weak against high-frequency shake, heavy motion blur and rolling shutter. It needs future frames (offline only).
- Parallax and big foreground movers bias the global estimate. Low-texture scenes (sky, water, snow) yield too few corners.
- Recommendations: monitor the inlier ratio, cap implausible transforms, separate foreground from background, and use a causal filter for real time.
- 2026 notes: in OpenCV 5's C++ API, `goodFeaturesToTrack` moved to `features` and `estimateAffinePartial2D` to `geometry`. Also check for `None` returned from `goodFeaturesToTrack`.
