"""Audio/subtitle helpers shared by build_audio.py, plus the Tesseract fallback: per-chapter part cut lists for fvm.py.

usage: python make_film.py [--subs-only]
- reads cuts/film.json (written by cuts.py); one part per chapter
- music: the chapter songs as 48 kHz WAV (music/*.wav)
- film audio stem (film clock): songs ducked under every dialogue shot; dialogue cleaned (highpass, afftdn,
  presence EQ) and levelled to -16 LUFS per shot, L-cuts via "audio_source"; quiet natural sound under ambient shots;
  drones/slow motion silent. The stem is loudness-normalised (-16 LUFS, true peak <= -1.5 dBTP) and sliced per part.
- parts/partN.json cut lists for fvm.py (title card on part 1, fade to black at the end of the last part)
- exports/<film>.srt on the film clock, with project.json "fix"/"sub_fix"/"drop" applied
The main render path is build_audio.py + render4k.py; this script is only for the tsrct build.
"""
import json, re, subprocess, sys
from pathlib import Path
import fvm
import project

WORK = fvm.WORK
ROOT = fvm.ROOT
CUTS = WORK / "cuts"
PARTS = WORK / "parts"
MUSIC_LUFS = -17.0      # music level between talking moments
DUCK_DB = -12.0         # music under talking: quiet background, never cut
DIALOGUE_LUFS = -16.0
AMBIENT_LUFS = -30.0    # natural sound under music-led shots
CLEAN = "highpass=f=90,afftdn=nf=-25,equalizer=f=3000:t=q:w=1.2:g=3"
NO_AUDIO = project.NO_AUDIO
PER_SHOT = project.PER_SHOT
# Transcribers mishear names: list regex fixes in project.json "fix", e.g. [["\\bJon\\b", "John"]], and literal
# subtitle fixes in "sub_fix" ([["garbled words", "fixed words"]], "" drops a fragment); "drop" removes whole cues.
FIX = project.FIX
SUB_FIX = project.SUB_FIX
DROP = project.DROP


def fix(t):
    for a, b in FIX:
        t = re.sub(a, b, t)
    return t


def film():
    return json.load(open(CUTS / "film.json", encoding="utf-8"))


def shots(f=None):
    out = []
    for s in (f or film())["shots"]:
        s["part"] = s["ch"]
        s.setdefault("speed", 1.0)
        s.setdefault("audio", "ambient")
        out.append(s)
    return out


def songs(f):
    """(song stem, film start, length, fade in, fade out) per chapter, from cuts/film.json."""
    return [(c["song"], c["start"] or 0.0, c["length"], 0.05, c.get("fade", 1.5))
            for _, c in sorted(f["chapters"].items(), key=lambda kv: int(kv[0]))]


def music_wavs(songs_):
    for stem, *_ in songs_:
        dst = ROOT / "music" / (stem + ".wav")
        if not dst.exists():
            src = next(p for p in (ROOT / "music").glob(stem + ".*") if p.suffix != ".wav")
            fvm.ff("-i", str(src), "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(dst))


def merge(wins, gap=1.2):
    wins = sorted(wins)
    out = []
    for a, b in wins:
        if out and a - out[-1][1] < gap:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def origin(s, src):
    """Film time of source second 0 for this shot's sound: same clip = locked to the picture (J/L-cuts
    just extend the range); a different clip (cutaway over continuing sound) starts at the shot start."""
    return s["g_at"] - (s["in"] if src["clip"] == s["clip"] else src["in"])


def audio_items(sh, songs_):
    items, talk = [], []
    for s in sh:
        clip, t0, d = s["clip"], s["g_at"], (s["out"] - s["in"]) / s["speed"]
        if s["audio"] == "dialogue":
            src = s.get("audio_source") or {"clip": clip, "in": s["in"], "out": s["out"]}
            t0 = origin(s, src) + src["in"]
            p = items[-1] if items else None
            if (p and p["kind"] == "dialogue" and p["src"] == "clip:" + src["clip"] and abs(p["out"] - src["in"]) < 0.02
                    and abs(p["t"] + p["out"] - p["in"] - t0) < 0.02):
                p["out"] = src["out"]           # one continuous recording under cutaways (L-cut): level it as one piece
            else:
                items.append({"src": "clip:" + src["clip"], "in": src["in"], "out": src["out"], "t": t0,
                              "norm": DIALOGUE_LUFS, "af": CLEAN, "fade": [0.06, 0.12], "kind": "dialogue"})
            talk.append((t0, t0 + src["out"] - src["in"]))
        elif s["audio"] == "ambient" and s["speed"] == 1.0 and clip not in NO_AUDIO:
            items.append({"src": "clip:" + clip, "in": s["in"], "out": s["out"], "t": t0,
                          "norm": AMBIENT_LUFS, "af": "highpass=f=90", "fade": [0.3, 0.3], "kind": "ambient"})
    ducks = [(a, b, DUCK_DB) for a, b in merge(talk)]
    for stem, t0, d, fi, fo in songs_:
        items.append({"src": "music:" + stem, "in": 0.0, "out": d, "t": t0, "norm": MUSIC_LUFS,
                      "fade": [fi, fo], "duck": ducks, "kind": "music"})
    return items, ducks


def envelope(it, g, d):
    """Gain points on the item's own clock (same scheme as fvm.build)."""
    fi, fo = it.get("fade") or [0.05, 0.05]
    base = fvm.db2lin(g)
    pts = [(0, 0.0), (max(fi, 0.02), base)]
    for (w0, w1, ddb) in it.get("duck", []):
        a0, a1 = w0 - it["t"], w1 - it["t"]
        if a1 <= 0 or a0 >= d:
            continue
        lo = fvm.db2lin(g + ddb)
        pts += [(max(a0 - 0.4, 0.03), base), (max(a0, 0.04), lo), (min(a1, d - 0.05), lo), (min(a1 + 0.4, d - 0.04), base)]
    pts += [(max(d - max(fo, 0.02), 0.05), base), (d, 0.0)]
    return sorted({round(p[0], 3): p for p in pts}.values())


def film_stem(items, total):
    rows = []
    for j, it in enumerate(items):
        path, g = fvm.prep_audio(it)
        if it["kind"] == "dialogue":
            g = min(g, 12.0)            # a mostly-quiet slice must not be pumped up
        elif it["kind"] == "ambient":
            g = min(g, 8.0)             # don't lift quiet natural sound into hiss
        d = min(it["out"] - it["in"], total - it["t"])
        rows.append((j, it, path, g, it["t"], d, envelope(it, g, d)))
        print("  audio %02d %-8s %-40s t=%7.2f d=%6.2f gain %+5.1f dB" % (j, it["kind"], it["src"][-40:], it["t"], d, g), flush=True)
    raw = fvm.premix("film", rows, total)
    out = fvm.SRC / "audio" / "film_stem_norm.wav"
    # two-pass loudnorm to -16 LUFS, true peak <= -1.5 dBTP, linear gain (no pumping)
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(raw), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       **fvm.low_priority()).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    fvm.ff("-i", str(raw), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:measured_I=%s:measured_TP=%s:measured_LRA=%s:"
           "measured_thresh=%s:offset=%s" % (m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"]),
           "-ar", "48000", "-c:a", "pcm_s24le", str(out))
    return out


def subtitles(sh):
    cues = []
    for s in sh:
        if s["audio"] != "dialogue":
            continue
        src = s.get("audio_source") or {"clip": s["clip"], "in": s["in"], "out": s["out"]}
        tj = project.transcripts() / (Path(src["clip"]).stem + ".json")
        if not tj.exists():
            continue
        for seg in json.load(open(tj, encoding="utf-8"))["segments"]:
            words = [w for w in seg.get("words", []) if src["in"] <= w["t"] < src["out"] - 0.1]
            if not words:
                continue
            o = origin(s, src)
            a = o + words[0]["t"]
            b = o + min(seg["end"], src["out"])
            text = fix(" ".join(w["w"] for w in words)).strip()
            for x, y in SUB_FIX:
                text = text.replace(x, y).strip()
            if text and text not in DROP:
                cues.append([a, max(b, a + 1.0), text])
    cues.sort()
    for i in range(len(cues) - 1):          # no overlaps
        cues[i][1] = min(cues[i][1], cues[i + 1][0] - 0.05)
    out = []
    for a, b, t in cues:
        if len(t) > 42:                     # two lines at a word boundary near the middle
            cut = min((abs(i - len(t) / 2), i) for i, c in enumerate(t) if c == " ")[1]
            t = t[:cut] + "\n" + t[cut + 1:]
        out.append((a, b, t))
    return out


def fmt(t):
    h, r = divmod(max(t, 0), 3600)
    m, s = divmod(r, 60)
    return ("%02d:%02d:%06.3f" % (h, m, s)).replace(".", ",")


def write_srt(sh):
    subs = subtitles(sh)
    fvm.EXPORTS.mkdir(exist_ok=True)
    srt = fvm.EXPORTS / (project.FILM + ".srt")
    srt.write_text("".join("%d\n%s --> %s\n%s\n\n" % (i, fmt(a), fmt(b), t) for i, (a, b, t) in enumerate(subs, 1)),
                   encoding="utf-8")
    return subs


def main():
    f = film()
    sh = shots(f)
    if "--subs-only" in sys.argv:
        print("%d subtitle cues" % len(write_srt(sh)))
        return
    total = round(max(s["g_at"] + (s["out"] - s["in"]) / s["speed"] for s in sh), 3)
    parts = sorted({s["part"] for s in sh})
    bounds = {b: (min(s["g_at"] for s in sh if s["part"] == b),
                  max(s["g_at"] + (s["out"] - s["in"]) / s["speed"] for s in sh if s["part"] == b)) for b in parts}
    print("film %.2f s; parts %s" % (total, {b: tuple(round(x, 2) for x in v) for b, v in bounds.items()}))
    sg = songs(f)
    music_wavs(sg)
    items, ducks = audio_items(sh, sg)
    stem = film_stem(items, total)
    PARTS.mkdir(exist_ok=True)
    for b in parts:
        a, z = bounds[b]
        part_wav = fvm.SRC / "audio" / ("part%d_stem.m4a" % b)     # AAC: little-endian PCM can play silent in Tesseract
        fvm.ff("-ss", "%.3f" % a, "-to", "%.3f" % z, "-i", str(stem), "-c:a", "aac", "-b:a", "320k", "-ar", "48000", str(part_wav))
        cards = []
        for x in sh:
            if x["part"] == b and x.get("title"):
                cards.append({"style": "title", "text": x["title"]["text"], "t": x["g_at"] - a + x["title"].get("at", 0.0),
                              "d": x["title"].get("d", 6.0)})
        cut = {"id": "part%d" % b, "out": "%s - part %d" % (project.FILM, b), "mix": str(part_wav),
               "fade_in": 0.6 if b == parts[0] else 0.0, "fade_out": 3.0 if b == parts[-1] else 0.0, "audio": [],
               "cards": cards, "shots": []}
        for s in (x for x in sh if x["part"] == b):
            shot = {"clip": s["clip"], "in": s["in"], "out": s["out"], "speed": s["speed"],
                    "note": "%s %s" % (Path(s["clip"]).stem[-8:], (s.get("line") or s.get("why") or "")[:50])}
            for k in ("phone_y", "crop", "stab", "grade"):
                if k in s:
                    shot[k] = s[k]
            shot.update(PER_SHOT.get(s["clip"], {}))
            cut["shots"].append(shot)
        (PARTS / ("part%d.json" % b)).write_text(json.dumps(cut, indent=1), encoding="utf-8")
    subs = write_srt(sh)
    json.dump({"total": total, "bounds": bounds, "ducks": ducks, "stem": str(stem), "subs": len(subs)},
              open(WORK / "checks" / "film_audio.json", "w"), indent=1)
    print("stem %s | %d subtitle cues | %d duck windows | lufs %s" % (stem.name, len(subs), len(ducks), fvm.lufs(stem)))


if __name__ == "__main__":
    main()
