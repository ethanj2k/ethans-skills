"""Beat grid, bars, section boundaries and energy for each song in the project's music/ folder.

usage: python music_analyze.py  -> checks/music.json, prints a summary per song
- beats: librosa beat tracker (onset-strength DP); tempo
- bars: groups of 4 beats; the phase is the one whose bar starts carry the most onset energy (downbeat estimate)
- sections: agglomerative segmentation of beat-synchronous chroma+MFCC, boundaries snapped to bar lines
- energy: RMS per bar (dB rel. peak), so quiet intros/breaks/outros and loud choruses are visible
- end: where the music actually stops (trailing silence trimmed)
I can't hear the songs: section labels are inferred from energy and repetition only.
"""
import json, os, subprocess
from pathlib import Path
import numpy as np
import librosa

WORK = Path(__file__).resolve().parent
MUSIC = WORK.parent.parent / "music"           # <project>/music when the scripts sit in <project>/.work/<version>/
if (WORK / "project.json").exists():
    import sys
    sys.path.insert(0, str(WORK))
    import project
    MUSIC = project.ROOT / "music"
SR = 22050


def load(p):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def analyse(p):
    y = load(p)
    dur = len(y) / SR
    rms_f = librosa.feature.rms(y=y, hop_length=512)[0]
    loud = np.where(rms_f > rms_f.max() * 10 ** (-40 / 20))[0]
    end = float(librosa.frames_to_time(loud[-1], sr=SR, hop_length=512)) if len(loud) else dur
    onset = librosa.onset.onset_strength(y=y, sr=SR)
    tempo, beats = librosa.beat.beat_track(onset_envelope=onset, sr=SR, units="frames")
    bt = librosa.frames_to_time(beats, sr=SR)
    # downbeat phase: which of the 4 beat positions has the strongest onsets on average
    strength = onset[beats]
    phase = int(np.argmax([strength[k::4].mean() for k in range(4)]))
    bars = bt[phase::4]
    # sections from beat-synchronous features
    chroma = librosa.feature.chroma_cqt(y=y, sr=SR)
    mfcc = librosa.feature.mfcc(y=y, sr=SR, n_mfcc=13)
    feat = np.vstack([librosa.util.sync(chroma, beats), librosa.util.sync(mfcc, beats)])
    feat = librosa.util.normalize(feat, axis=1)
    k = max(4, min(10, int(round(dur / 25))))
    bounds = librosa.segment.agglomerative(feat, k)
    bound_t = sorted({0.0} | {float(bt[min(b, len(bt) - 1)]) for b in bounds if b > 0})
    snapped = sorted({0.0} | {float(bars[np.argmin(np.abs(bars - t))]) for t in bound_t[1:]})
    # energy per bar
    S = np.abs(librosa.stft(y, hop_length=512))
    rms = librosa.feature.rms(S=S)[0]
    rt = librosa.frames_to_time(np.arange(len(rms)), sr=SR, hop_length=512)
    peak = rms.max()
    bar_db = []
    edges = list(bars) + [end]
    for a, b in zip(edges[:-1], edges[1:]):
        m = rms[(rt >= a) & (rt < b)]
        bar_db.append(round(float(20 * np.log10(max(m.mean(), 1e-6) / peak)), 1) if len(m) else None)
    secs = []
    sb = snapped + [end]
    for a, b in zip(sb[:-1], sb[1:]):
        if b - a < 1:
            continue
        m = rms[(rt >= a) & (rt < b)]
        secs.append({"start": round(a, 2), "end": round(b, 2), "db": round(float(20 * np.log10(max(m.mean(), 1e-6) / peak)), 1)})
    return {"file": p.name, "duration_s": round(dur, 2), "music_end_s": round(end, 2), "tempo": round(float(np.atleast_1d(tempo)[0]), 1),
            "beats": [round(float(t), 3) for t in bt], "bars": [round(float(t), 3) for t in bars],
            "bar_db": bar_db, "sections": secs}


def main():
    out = []
    for p in sorted(MUSIC.glob("*.*")):
        if p.suffix.lower() not in (".mp3", ".opus", ".m4a", ".wav", ".flac") or p.stem.endswith("_48k"):
            continue
        r = analyse(p)
        out.append(r)
        print("%s  %.1f s (music ends %.1f)  %.1f bpm  %d bars" % (r["file"], r["duration_s"], r["music_end_s"], r["tempo"], len(r["bars"])))
        print("   sections: " + "  ".join("%.1f-%.1f(%+.0f)" % (s["start"], s["end"], s["db"]) for s in r["sections"]))
    (WORK / "checks").mkdir(exist_ok=True)
    json.dump(out, open(WORK / "checks" / "music.json", "w"), indent=1)


if __name__ == "__main__":
    main()
