"""Per-project settings for the film pipeline, read from project.json beside these scripts.

Copy project.example.json to project.json and fill it in. Relative paths are resolved against this folder
(the version folder, e.g. <project>/.work/v1/). See project.example.json for every key.
"""
import json, os, sys
from pathlib import Path

WORK = Path(__file__).resolve().parent
CONFIG = WORK / "project.json"


def _load():
    if not CONFIG.exists():
        sys.exit("project.json is missing in %s.\nCopy project.example.json to project.json and fill in the footage, "
                 "catalog and delivery folders, the film name and the chapter table." % WORK)
    try:
        return json.loads(CONFIG.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit("project.json is not valid JSON: %s" % e)


P = _load()


def path(key, default=None):
    """A path setting, resolved against the version folder; None when unset and no default."""
    v = P.get(key) or default
    if v is None:
        return None
    p = Path(os.path.expandvars(os.path.expanduser(str(v))))
    return p if p.is_absolute() else (WORK / p).resolve()


def need(key):
    v = P.get(key)
    if v in (None, ""):
        sys.exit("project.json: '%s' is required" % key)
    return v


FILM = P.get("film", "My Film")                           # film name: export/subtitle file names and mux title
ROOT = path("project_dir", str(WORK.parent.parent))        # project folder: music/, sources/, exports/
RAW = path("raw")                                          # footage folder (read-only)
CATALOG = path("catalog")                                  # footage-catalog output: inventory.csv, transcripts/
DELIVER = path("deliver")                                  # where finished films are copied (no overwrite)
PHONE = path("phone_dir", str(ROOT / "sources" / "phone"))  # portrait phone clips (IMG_*.MOV)
FONT = path("title_font", "fonts/DMSerifDisplay-Italic.ttf")
LABEL_FONT = P.get("label_font")                           # strip labels; auto-detected when unset
OUT = path("out", str(ROOT / "exports" / "final" / (FILM + " (4K).mp4")))
PRESET = os.environ.get("RENDER_PRESET") or P.get("preset", "medium")
CHAPTERS = {int(k): v for k, v in (P.get("chapters") or {}).items()}   # {n: {"song", "length", "fade"}}
FIX = [tuple(x) for x in P.get("fix", [])]                 # regex name fixes for subtitles
SUB_FIX = [tuple(x) for x in P.get("sub_fix", [])]         # literal subtitle fixes ("" drops a fragment)
DROP = set(P.get("drop", []))                              # subtitle cues to drop entirely
PER_SHOT = P.get("per_shot", {})                           # {clip: {"vf_pre": [...], "vf_post": [...], ...}}
NO_AUDIO = set(P.get("no_audio", []))                      # clips whose own sound is never used


def inventory_csv():
    if CATALOG is None:
        sys.exit("project.json: 'catalog' is required (the footage-catalog output folder)")
    p = CATALOG / "inventory.csv"
    if not p.exists():
        sys.exit("no inventory.csv in %s: run the footage-catalog skill first" % CATALOG)
    return p


def transcripts():
    return (CATALOG / "transcripts") if CATALOG else WORK / "transcripts"


def raw_dir():
    if RAW is None:
        sys.exit("project.json: 'raw' (the footage folder) is required")
    return RAW
