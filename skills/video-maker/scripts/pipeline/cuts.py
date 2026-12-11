"""Merge cuts/ch1..N.json into cuts/film.json on the film clock and validate them against the cut rules (see the PICK-BRIEF rules).

usage: python cuts.py [--motion]      (--motion re-measures every shot with motion_timeline.py, ~10 min)
Chapters run back to back, each exactly its song's length (songs play whole). Prints the timing and every rule failure.
The chapter table (song file stem, length, fade) comes from project.json "chapters".
"""
import csv, json, math, sys
from pathlib import Path

WORK = Path(__file__).resolve().parent
sys.path.insert(0, str(WORK))
import project

FPS = 30
CH = {n: (c["song"], float(c["length"])) for n, c in sorted(project.CHAPTERS.items())}
FADE = {n: float(c.get("fade", 1.5)) for n, c in project.CHAPTERS.items()}   # a song that ends early fades out at a section boundary
if not CH:
    sys.exit("project.json: 'chapters' is empty")
ANGLE = {"pan-R": 0, "tilt-D": 90, "pan-L": 180, "tilt-U": 270}


def inventory():
    rows = csv.DictReader(open(project.inventory_csv(), encoding="utf-8"))
    inv = {r["name"]: (float(r["dur"] or 0), r["fps"]) for r in rows}
    phone = WORK / "phone_inventory.csv"
    if phone.exists():
        inv.update({r["name"]: (float(r["dur"]), r["fps"]) for r in csv.DictReader(open(phone, encoding="utf-8"))})
    return inv


def main():
    inv = inventory()
    music = {m["file"].rsplit(".", 1)[0]: m for m in json.load(open(WORK / "checks" / "music.json"))}
    shots, issues, t0 = [], [], 0.0
    starts = {}
    for ch, (song, L) in CH.items():
        p = WORK / "cuts" / ("ch%d.json" % ch)
        if not p.exists():
            issues.append("ch%d: missing" % ch)
            t0 += L
            continue
        ss = json.load(open(p, encoding="utf-8"))
        starts[ch] = t0
        at = 0.0
        for s in ss:
            s["ch"] = ch
            s["screen_s"] = round((s["out"] - s["in"]) / s.get("speed", 1.0), 4)
            if abs(s["ch_at"] - at) > 0.02:
                issues.append("ch%d %s: ch_at %.3f, running total %.3f" % (ch, s["clip"][-12:], s["ch_at"], at))
            s["g_at"] = round(t0 + at, 4)
            at += s["screen_s"]
            shots.append(s)
        if abs(at - L) > 0.02:
            issues.append("ch%d: length %.3f, must be %.2f" % (ch, at, L))
        t0 += L
    total = round(t0, 3)
    used = {}
    prev = None
    for i, s in enumerate(shots, 1):
        s["shot"] = i
        c, a, o, sp = s["clip"], s["in"], s["out"], s.get("speed", 1.0)
        tag = "shot %d (ch%d %s %.1f-%.1f)" % (i, s["ch"], c[-12:-6], a, o)
        d, fps = inv.get(c, (None, ""))
        if d is None:
            issues.append(tag + ": unknown clip")
        else:
            if a < 2.0:
                issues.append(tag + ": in < 2 s")
            if o > d - 1.0 + 0.01:
                issues.append(tag + ": out within the last 1 s (dur %.1f)" % d)
            if sp != 1.0 and not fps.startswith(("60000", "60/")):
                issues.append(tag + ": slow motion on %s fps" % fps)
        if sp != 1.0 and s.get("audio") != "none":
            issues.append(tag + ": slow motion must be silent")
        for (b0, b1) in used.get(c, []):                       # no source moment reused
            if a < b1 - 0.05 and o > b0 + 0.05:
                issues.append(tag + ": overlaps an earlier use of the same clip (%.1f-%.1f)" % (b0, b1))
        used.setdefault(c, []).append((a, o))
        gap = (a - prev["out"]) if prev and a >= prev["out"] else ((prev["in"] - o) if prev else 99)
        if prev and prev["clip"] == c and gap < 10:
            issues.append(tag + ": same clip back-to-back with < 10 s skipped (jump cut)")
        mn = 1.5
        if s["screen_s"] < mn - 0.01:
            issues.append(tag + ": %.2f s < %.1f s minimum" % (s["screen_s"], mn))
        if s["screen_s"] > 8.0 and "hold" not in (s.get("why", "") + s.get("role", "")).lower() and s.get("audio") != "dialogue":
            issues.append(tag + ": %.1f s > 8 s without a 'hold' reason (warning)" % s["screen_s"])
        prev = s
    # settled ends and matching move directions, from the pickers' motion summaries (or re-measured)
    if "--motion" in sys.argv:
        from motion_timeline import analyse
        for s in shots:
            s["motion"], _ = analyse(s["clip"], s["in"], s["out"])
    for a_, b_ in zip(shots, shots[1:]):
        ma, mb = a_.get("motion") or {}, b_.get("motion") or {}
        if a_["ch"] != b_["ch"]:
            continue
        if ma.get("ends_mid_move"):
            da, db = ma.get("dir_out"), mb.get("dir_in")
            ok = da in ANGLE and db in ANGLE and min(abs(ANGLE[da] - ANGLE[db]), 360 - abs(ANGLE[da] - ANGLE[db])) <= 45
            if not ok:
                issues.append("cut %d->%d: shot %d ends mid-move (%s) into %s (mid-move cut)" % (a_["shot"], b_["shot"], a_["shot"], da, db))
    # share of cuts on beats/bars
    on_beat = on_bar = n = 0
    for s in shots[1:]:
        ch = s["ch"]
        if ch not in starts:
            continue
        m = music[CH[ch][0]]
        tc = s["g_at"] - starts[ch]
        if tc < 0.05:
            continue
        n += 1
        on_beat += min(abs(b - tc) for b in m["beats"]) <= 0.1
        on_bar += min(abs(b - tc) for b in m["bars"]) <= 0.1
    talk = sum(s["screen_s"] for s in shots if s.get("audio") == "dialogue")
    slow = [s["shot"] for s in shots if s.get("speed", 1.0) != 1.0]
    titles = [(s["shot"], s.get("title") or s.get("place_title")) for s in shots if s.get("title") or s.get("place_title")]
    json.dump({"total": total, "fps": FPS, "chapters": {c: {"song": CH[c][0], "start": starts.get(c), "length": CH[c][1], "fade": FADE[c]} for c in CH},
               "shots": shots}, open(WORK / "cuts" / "film.json", "w", encoding="utf-8"), indent=1)
    print("total %.2f s (%d:%05.2f), %d shots, dialogue %.0f s, slow-mo shots %s" % (total, total // 60, total % 60, len(shots), talk, slow))
    if n:
        print("cuts within 0.1 s: of a beat %.0f%%, of a bar %.0f%% (aim for >= 70%% on beats)" % (100 * on_beat / n, 100 * on_bar / n))
    print("titles:", titles)
    print("ISSUES (%d):" % len(issues) if issues else "checks OK", *issues, sep="\n  ")


if __name__ == "__main__":
    main()
