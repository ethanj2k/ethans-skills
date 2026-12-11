# librosa beat tracking (cutting to music)

- **Author:** librosa developers (Brian McFee et al.); algorithm by Dan Ellis
- **Sources:** https://librosa.org/doc/0.11.0/generated/librosa.beat.beat_track.html (and the main/1.0rc docs); Ellis, "Beat tracking by dynamic programming", J. New Music Research 36(1), 2007; maintainer advice on the librosa Google Group
- **Type:** Library documentation + paper
- **Why it is well regarded:** It is the standard Python music-analysis library. `beat_track` is simple, dependency-light and good enough to snap montage cuts to the beat.

## API (0.11)
```python
librosa.beat.beat_track(*, y=None, sr=22050, onset_envelope=None, hop_length=512,
                        start_bpm=120.0, tightness=100, trim=True, bpm=None,
                        prior=None, units='frames', sparse=True)
```
Algorithm (Ellis 2007): (1) onset strength envelope, (2) tempo estimate from onset autocorrelation, (3) dynamic programming picks onset peaks consistent with that tempo.

## Cut-to-beat recipe
```python
import librosa, numpy as np
y, sr = librosa.load("song.mp3", sr=22050, mono=True)
onset_env = librosa.onset.onset_strength(y=y, sr=sr, aggregate=np.median)
tempo, beats = librosa.beat.beat_track(onset_envelope=onset_env, sr=sr, units="time")
# downbeat-ish grid: every 4th beat; or every 2nd beat for faster pacing
cut_points = beats[::4]
# strongest accents for "hit" moments
onset_t = librosa.times_like(onset_env, sr=sr)
peaks = librosa.util.peak_pick(onset_env, pre_max=3, post_max=3, pre_avg=3, post_avg=5, delta=0.5, wait=10)
accent_times = onset_t[peaks]
```
Then assign shots to the intervals between cut points: the best-scoring shots get the slots near strong accents, and long calm shots get slow sections. Trim each shot to fit its slot. Snap shot in-points to their own motion peaks if you want "action on the beat".

## Tuning tips
- If beats look too rigidly spaced, lower `tightness` (maintainer's advice). Give `start_bpm` near the true tempo, or pass `bpm=` if you know it.
- `onset_strength` defaults differ slightly from what `beat_track` uses internally. Pass the same parameters if you need to reproduce it exactly.
- If no onsets are found it returns 0 BPM and an empty list. Handle that for ambient tracks.
- `units="time"` returns seconds directly. Otherwise convert with `librosa.frames_to_time(beats, sr=sr, hop_length=512)`.

## Limitations
- There is no downbeat or bar detection; `beats[::4]` assumes 4/4 and that the first beat is a downbeat. Use madmom's downbeat tracker if bars matter.
- Rubato, live recordings and tempo changes hurt it.
