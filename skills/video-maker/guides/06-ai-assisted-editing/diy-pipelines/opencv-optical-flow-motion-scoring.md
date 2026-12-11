# OpenCV optical flow (Lucas-Kanade and Farneback) for motion and shake scoring

- **Author:** OpenCV project (tutorial and official Python samples)
- **Sources:** https://docs.opencv.org/4.x/d4/dee/tutorial_optical_flow.html ; samples `samples/python/tutorial_code/video/optical_flow/optical_flow.py` and `optical_flow_dense.py` in https://github.com/opencv/opencv (parameters below are from those samples)
- **Type:** Official tutorial + sample code
- **Why it is well regarded:** It is the reference implementation of the two standard flow methods. Dense flow magnitude is the usual DIY "how much is moving" signal, used for action detection, auto-editor-style motion cuts and shake estimation.

## Sparse: Lucas-Kanade (official sample parameters)
```python
feature_params = dict(maxCorners=100, qualityLevel=0.3, minDistance=7, blockSize=7)
lk_params = dict(winSize=(15, 15), maxLevel=2,
                 criteria=(cv.TERM_CRITERIA_EPS | cv.TERM_CRITERIA_COUNT, 10, 0.03))
p0 = cv.goodFeaturesToTrack(old_gray, mask=None, **feature_params)
p1, st, err = cv.calcOpticalFlowPyrLK(old_gray, frame_gray, p0, None, **lk_params)
```

## Dense: Farneback (official sample)
```python
flow = cv.calcOpticalFlowFarneback(prvs, nxt, None, 0.5, 3, 15, 3, 5, 1.2, 0)
# pyr_scale=0.5, levels=3, winsize=15, iterations=3, poly_n=5, poly_sigma=1.2, flags=0
mag, ang = cv.cartToPolar(flow[..., 0], flow[..., 1])
```

## Turning flow into editing signals (DIY recipe)
Downscale first (e.g. 320 px wide) and sample at 5-10 fps. Flow is expensive.
- **Activity / "something happens" score:** mean `mag` per frame. Peaks are candidate highlights. Near-zero runs are dead footage.
- **Global camera motion vs subject motion:** take the median flow vector (dx, dy) as the camera motion, and the residual magnitude as subject motion.
- **Shake:** high-pass the median (dx, dy) series over time (subtract a ~1 s moving average). The RMS of the residual divided by the frame width is jitter. Smooth pans stay low, handheld wobble scores high.
- **Whip-pan detection:** a large median magnitude for a few frames together with a blur spike marks unusable transitional frames, or natural cut points.

## Tips and limitations
- Farneback struggles with large displacements. Downscaling helps both speed and robustness, and the pyramid levels handle bigger moves.
- Lighting changes and compression noise create false flow. Mask burned-in timestamps and black borders.
- Learned flow (RAFT etc.) is more accurate but GPU-heavy. For scoring, Farneback on downscaled frames is usually enough.
