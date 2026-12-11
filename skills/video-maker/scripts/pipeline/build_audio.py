"""Film sound from cuts/film.json (the fix for "the music fades whenever nobody talks").

usage: python build_audio.py  -> sources/audio/film_stem_norm.wav, exports/<film>.srt, checks/audio.json
- music: each chapter's song played WHOLE from its chapter start at one steady level; the only level change is a
  -9 dB duck under the actual spoken words of kept dialogue (word timings, 0.4 s ramps), never for quiet stretches
- dialogue: the kept lines (and the recap narration via audio_source), cleaned and levelled to -16 LUFS
- ambience: every other shot's own sound at -30 LUFS, extended 0.5 s past both edges with 0.5 s fades so it crossfades
  across cuts instead of switching on and off (no music-only stretches, no hard edges)
- whole mix: two-pass loudnorm to -14 LUFS, true peak <= -1.5 dBTP (linear gain, no pumping)
"""
import csv, json, subprocess
from pathlib import Path
import fvm
import make_film as mf
import project

WORK = fvm.WORK
FILM = project.FILM
MUSIC_LUFS, DUCK_DB, DIALOGUE_LUFS, AMBIENT_LUFS, EXT = -17.0, -9.0, -16.0, -30.0, 0.5
TRANS = project.transcripts()
DUR = {r["name"]: float(r["dur"] or 0) for r in csv.DictReader(open(project.inventory_csv(), encoding="utf-8"))}
if (WORK / "phone_inventory.csv").exists():
    DUR.update({r["name"]: float(r["dur"]) for r in csv.DictReader(open(WORK / "phone_inventory.csv", encoding="utf-8"))})


def words(clip, a, b):
    """(start, end) of each transcribed word inside [a, b) of the clip (end estimated from the next word)."""
    tj = TRANS / (Path(clip).stem + ".json")
    if not tj.exists():
        return []
    ws = [w["t"] for seg in json.load(open(tj, encoding="utf-8"))["segments"] for w in seg.get("words", [])]
    ws.sort()
    out = []
    for i, t in enumerate(ws):
        if a <= t < b:
            e = min(ws[i + 1] if i + 1 < len(ws) else t + 0.5, t + 0.8)
            out.append((t, min(e, b)))
    return out


def music_wavs(film):
    for c in film["chapters"].values():
        stem = c["song"]
        dst = fvm.ROOT / "music" / (stem + ".wav")
        if not dst.exists():
            src = next(p for p in (fvm.ROOT / "music").glob(stem + ".*") if p.suffix != ".wav")
            fvm.ff("-i", str(src), "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(dst))


def voice_shot(film, s):
    """A copy of a dialogue shot whose clock places its voice correctly: audio_source.at (chapter time, set by a
    picker for narration pieces that run across shot boundaries) wins over the shot's own position."""
    src = s.get("audio_source") or {"clip": s["clip"], "in": s["in"], "out": s["out"]}
    if "at" not in src:
        return s, src
    v = dict(s, clip=src["clip"], **{"in": src["in"], "out": src["out"]})
    v["g_at"] = film["chapters"][s["ch"]]["start"] + src["at"]
    v.pop("audio_source", None)
    return v, {"clip": src["clip"], "in": src["in"], "out": src["out"]}


def items(film):
    its, talk = [], []
    for s0 in film["shots"]:
        t0 = s0["g_at"]
        if s0.get("audio_source") and s0.get("audio") != "dialogue":
            # a voice laid over a shot that keeps its own natural sound (or none): add the voice as its own item,
            # then fall through to the shot's own audio below
            v, vsrc = voice_shot(film, s0)
            vst = mf.origin(v, vsrc) + vsrc["in"]
            its.append({"src": "clip:" + vsrc["clip"], "in": vsrc["in"], "out": vsrc["out"], "t": vst, "norm": DIALOGUE_LUFS,
                        "af": mf.CLEAN, "fade": [0.08, 0.15], "kind": "dialogue"})
            off = vst - vsrc["in"]
            talk += [(off + w0 - 0.15, off + w1 + 0.25) for w0, w1 in words(vsrc["clip"], vsrc["in"], vsrc["out"])]
        s, src = voice_shot(film, s0) if s0.get("audio") == "dialogue" else (s0, None)
        if s.get("audio") == "dialogue":
            st = mf.origin(s, src) + src["in"]
            its.append({"src": "clip:" + src["clip"], "in": src["in"], "out": src["out"], "t": st, "norm": DIALOGUE_LUFS,
                        "af": mf.CLEAN, "fade": [0.08, 0.15], "kind": "dialogue"})
            off = st - src["in"]
            talk += [(off + w0 - 0.15, off + w1 + 0.25) for w0, w1 in words(src["clip"], src["in"], src["out"])]
        elif s.get("audio") == "ambient" and s.get("speed", 1.0) == 1.0:
            a = max(0.0, s["in"] - EXT)
            b = min(DUR.get(s["clip"], s["out"]), s["out"] + EXT)
            its.append({"src": "clip:" + s["clip"], "in": a, "out": b, "t": t0 - (s["in"] - a), "norm": AMBIENT_LUFS,
                        "af": "highpass=f=90", "fade": [EXT, EXT], "kind": "ambient"})
    ducks = [(a, b, DUCK_DB) for a, b in mf.merge(talk, gap=1.0)]
    music = []
    mus = {m["file"].rsplit(".", 1)[0]: m for m in json.load(open(WORK / "checks" / "music.json"))}
    for c in film["chapters"].values():
        end = min(mus[c["song"]]["music_end_s"], c["length"])
        music.append({"src": "music:" + c["song"], "in": 0.0, "out": end, "t": c["start"], "norm": None,
                      "fade": [0.05, c.get("fade", 1.5)], "duck": ducks, "kind": "music"})
    return its + music, ducks


def music_gain(stems):
    """One shared gain for all songs, so they sit at the same loudness (measured on each whole song)."""
    g = {}
    for st in stems:
        L = fvm.lufs(fvm.ROOT / "music" / (st + ".wav"))
        g[st] = MUSIC_LUFS - L if L is not None else 0.0
    return g


def premix_np(rows, total, out):
    """Numpy premix (the skill's fix for ffmpeg amix stalling): decode each item to f32, apply its gain envelope
    with np.interp, add it at its offset, write one 48 kHz stereo WAV."""
    import numpy as np
    SR = 48000
    mix = np.zeros((int(round(total * SR)) + SR, 2), np.float32)
    for (_, it, path, g, t0, d, pts) in rows:
        raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(path), "-t", "%.4f" % d, "-ac", "2", "-ar", str(SR),
                              "-f", "f32le", "-"], capture_output=True).stdout
        x = np.frombuffer(raw, np.float32).reshape(-1, 2)
        if not len(x):
            continue
        tt = np.arange(len(x)) / SR
        env = np.interp(tt, [p[0] for p in pts], [p[1] for p in pts]).astype(np.float32)
        a = int(round(t0 * SR))
        n = min(len(x), len(mix) - a)
        if n > 0:
            mix[a:a + n] += x[:n] * env[:n, None]
    mix = mix[:int(round(total * SR))]
    fvm.ff("-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "pipe:0", "-c:a", "pcm_f32le", str(out)) if False else None
    p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-c:a", "pcm_f32le", str(out)], input=mix.tobytes())
    if p.returncode:
        raise RuntimeError("premix write failed")
    return out


def main():
    film = json.load(open(WORK / "cuts" / "film.json", encoding="utf-8"))
    film["chapters"] = {int(k): v for k, v in film["chapters"].items()}
    music_wavs(film)
    its, ducks = items(film)
    mg = music_gain([c["song"] for c in film["chapters"].values()])
    rows = []
    for j, it in enumerate(its):
        path, g = fvm.prep_audio(it)
        if it["kind"] == "music":
            g = mg[it["src"].split(":", 1)[1]]
        elif it["kind"] == "dialogue":
            g = min(g, 12.0)
        else:
            g = min(g, 8.0)
        d = min(it["out"] - it["in"], film["total"] - it["t"])
        if it["t"] < 0:                      # an extended ambience item before the film start
            continue
        rows.append((j, it, path, g, it["t"], d, mf.envelope(it, g, d)))
    raw = premix_np(rows, film["total"], fvm.SRC / "audio" / "film_raw_mix.wav")
    out = fvm.SRC / "audio" / "film_stem_norm.wav"
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    fvm.ff("-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I=%s:measured_TP=%s:measured_LRA=%s:"
           "measured_thresh=%s:offset=%s" % (m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"]),
           "-ar", "48000", "-c:a", "pcm_s24le", str(out))
    subs = mf.subtitles([dict(voice_shot(film, s)[0], audio="dialogue") if (s.get("audio") == "dialogue" or s.get("audio_source")) else s
                         for s in film["shots"]])
    fvm.EXPORTS.mkdir(exist_ok=True)
    (fvm.EXPORTS / (FILM + ".srt")).write_text("".join("%d\n%s --> %s\n%s\n\n" % (i, mf.fmt(a), mf.fmt(b), t) for i, (a, b, t) in enumerate(subs, 1)),
                                               encoding="utf-8")
    rep = {"stem": str(out), "lufs": fvm.lufs(out), "duck_windows": len(ducks), "duck_seconds": round(sum(b - a for a, b, _ in ducks), 1),
           "items": len(rows), "subs": len(subs)}
    json.dump(rep, open(WORK / "checks" / "audio.json", "w"), indent=1)
    print(rep)


if __name__ == "__main__":
    main()
