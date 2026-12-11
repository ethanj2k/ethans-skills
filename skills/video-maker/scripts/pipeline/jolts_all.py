"""Run jolts.py on every video shot of a cut file (cuts/chN.json, cuts/film.json, or any list of shots).

usage: python jolts_all.py CUTFILE [--json OUT]
Prints one line per shot (CLEAN or the jolt times) and a total; exit code 1 if any shot has a jolt.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from jolts import check_range


def main():
    p = Path(sys.argv[1])
    d = json.loads(p.read_text(encoding="utf-8"))
    shots = d["shots"] if isinstance(d, dict) else d
    rows, bad = [], 0
    for i, s in enumerate(shots, 1):
        if "clip" not in s:
            continue
        js, _ = check_range(s["clip"], s["in"], s["out"])
        rows.append({"shot": i, "clip": s["clip"], "in": s["in"], "out": s["out"], "jolts": js})
        bad += bool(js)
        print("%3d %-9s %8.2f-%8.2f  %s" % (i, s["clip"], s["in"], s["out"],
                                            "CLEAN" if not js else "JOLT " + ", ".join("%.2f" % j["t"] for j in js)), flush=True)
    print("jolts_all: %d shots, %s" % (len(rows), "all clean" if not bad else "%d with jolts" % bad))
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(rows, indent=1), encoding="utf-8")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
