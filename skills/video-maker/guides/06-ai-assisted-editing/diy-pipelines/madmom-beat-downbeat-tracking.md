# madmom: neural beat, downbeat and onset tracking

- **Authors:** Sebastian Böck, Filip Korzeniowski, Jan Schlüter, Florian Krebs, Gerhard Widmer (JKU Linz / OFAI). Citation: Böck et al., ACM Multimedia 2016, DOI 10.1145/2964284.2973795
- **Source:** https://github.com/CPJKU/madmom (docs: madmom.readthedocs.io)
- **Type:** Research library with reference implementations and pretrained models
- **Why it is well regarded:** It has the reference implementations of state-of-the-art RNN + dynamic Bayesian network beat and downbeat trackers from MIREX-winning research. It is more accurate than librosa on difficult music, and it gives you **downbeats**, so you can cut on bar 1.

## Install
```bash
pip install madmom            # code + trained models
# from source: git clone --recursive (models live in a submodule)
```
You need ffmpeg for anything other than 44.1 kHz/16-bit WAV. Don't install from GitHub ZIPs; the model submodule will be missing.

## Command-line programs (installed to your PATH)
```bash
DBNBeatTracker single song.wav -o song.beats.txt        # one file
DBNBeatTracker batch *.wav -o beats/ -s .beats.txt      # many files
DBNBeatTracker online                                   # live input (pyaudio)
DBNDownBeatTracker single song.wav                      # beats with bar position (see /bin)
```
Use `-h` on the program or on each mode for options.

## Python (from the docs pattern)
```python
from madmom.features.beats import RNNBeatProcessor, DBNBeatTrackingProcessor
act = RNNBeatProcessor()("song.wav")
beats = DBNBeatTrackingProcessor(fps=100)(act)       # seconds
from madmom.features.downbeats import RNNDownBeatProcessor, DBNDownBeatTrackingProcessor
dact = RNNDownBeatProcessor()("song.wav")
bars = DBNDownBeatTrackingProcessor(beats_per_bar=[3, 4], fps=100)(dact)  # cols: time, beat-in-bar
downbeats = bars[bars[:, 1] == 1, 0]
```

## Licensing and maintenance caveats
- Code is BSD, but the **model files are CC BY-NC-SA 4.0**, so they are non-commercial. Contact the authors for commercial use.
- The package dates from the Python 2.7/3.5 era. Installs on recent Python or NumPy sometimes need a source build or a pinned NumPy. Test in a venv.

## When to choose it over librosa
Wedding first-dance edits, music videos, anything where cutting on the downbeat or a phrase change matters.
