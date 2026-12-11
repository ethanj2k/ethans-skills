# Face clustering with Python (dlib/face_recognition embeddings + DBSCAN)

- **Author:** Adrian Rosebrock (PyImageSearch), 2018
- **Source:** https://pyimagesearch.com/2018/07/09/face-clustering-with-python/
- **Type:** Tutorial with code
- **Why it is well regarded:** It is the canonical, easy-to-follow recipe for "group all the faces in my photos or videos by person with no labels". It is the basis of many home-media "who's in this clip" taggers.

## Method
1. **Detect faces:** `face_recognition.face_locations(rgb, model="cnn"|"hog")`. CNN is accurate but needs a GPU. HOG is the CPU option.
2. **Embed:** `face_recognition.face_encodings(rgb, boxes)` gives a 128-d vector per face from dlib's ResNet.
3. Store `{imagePath, loc, encoding}` records (pickled).
4. **Cluster:** `DBSCAN(metric="euclidean", n_jobs=-1).fit(encodings)`. DBSCAN is used because it finds the number of people itself and labels outliers `-1`. k-means needs k up front.
5. Visualise by sampling up to 25 faces per cluster into a 5x5 montage of 96x96 crops.

Results: 129 images of 5 footballers gave 5 clean clusters plus one outlier (a lookalike). Encoding took about 1-2 min on a GPU versus 20-30 min on a laptop CPU.

## Adapting it to video
- Run detection on **sampled frames** (e.g. 1-2 fps, or keyframes from PySceneDetect `save-images`), not every frame.
- Keep `(file, t, bbox)` with each embedding so clusters map back to timestamps. This gives "every shot containing person #3" queries.
- Drop tiny or blurry faces before clustering (box height under about 40 px, or a low Laplacian variance), because they become noise.
- Name the clusters once by hand, then assign new faces to the nearest cluster centroid.

## Limitations and tips (from the article and comments)
- The tutorial does not tune `eps` or `min_samples`. On real video, readers report over-splitting: one 10-minute, 5-person video produced 14 clusters. Tune `eps`: face_recognition's own same-person tolerance is 0.6, so an `eps` a little below that (about 0.4-0.5) is a reasonable starting point. Calibrate it on your own footage and merge clusters by hand.
- DBSCAN is slow on large sets. Rosebrock and dlib's author suggest Chinese Whispers (linear time) for big archives.
- Resize large frames before detection to avoid CUDA or `bad_alloc` memory errors.
- More modern embedders (e.g. ArcFace-family models) separate identities better than the 2017-era dlib model. The clustering logic stays the same.
- Face data is sensitive personal data. Keep it local.
