r"""Render a labelled frame strip of one clip window for choosing in/out points.

usage: python strip.py CLIP START END [STEP] [OUT.png]
  CLIP        full file name in the footage folder (project.json "raw"), a DJI short id (0610, or fly-0077
              for a drone export), or an IMG_ phone clip in sources/phone/
  START/END   source-clip seconds
  STEP        seconds between tiles (default 0.5 = every keyframe on the DJI camera,
              fast; 0.2 decodes every frame, use it on short windows)
  OUT         default checks/strips/<id>_<start>-<end>_<step>.png
Tiles are 320x180, 8 per row, labelled with source-clip time (s). Max 96 tiles.
Runs ffmpeg at idle priority with 4 threads.
"""
import os, subprocess, sys
from pathlib import Path

WORK = Path(__file__).resolve().parent
sys.path.insert(0, str(WORK))
import project
from lowprio import low_priority

PHONE = project.PHONE
FONT_CANDIDATES = [os.path.join(os.environ.get("WINDIR", "/nonexistent"), "Fonts", "arialbd.ttf"), "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                   "/Library/Fonts/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                   "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"]


def label_font():
    """A bold TTF for the tile labels (project.json "label_font", else the first common system font found),
    escaped for an ffmpeg filter argument."""
    hits = [project.LABEL_FONT] if project.LABEL_FONT else [f for f in FONT_CANDIDATES if Path(f).exists()]
    if not hits:
        sys.exit("no label font found: set project.json \"label_font\" to a .ttf file")
    return str(hits[0]).replace("\\", "/").replace(":", "\\:")


def resolve(clip):
    if clip.upper().startswith("IMG_"):        # portrait iPhone clips
        p = PHONE / (clip if clip.upper().endswith(".MOV") else clip + ".MOV")
        if p.exists():
            return p
    RAW = project.raw_dir()
    if (RAW / clip).exists():
        return RAW / clip
    fly = clip.startswith("fly-")
    key = clip[4:] if fly else clip
    hits = [p for p in RAW.glob("*.MP4") if (p.name.startswith("dji_fly") == fly) and
            (f"_{key}_" in p.name or p.stem.endswith(f"_{key}_D"))]
    if len(hits) != 1:
        sys.exit(f"clip {clip!r} matched {len(hits)} files")
    return hits[0]


def main():
    clip, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
    src = resolve(clip)
    out = Path(sys.argv[5]) if len(sys.argv) > 5 else WORK / "checks" / "strips" / f"{clip}_{a:g}-{b:g}_{step:g}.png"
    n = int(round((b - a) / step)) + 1
    if n > 96:
        sys.exit(f"window too long for this step: {n} tiles (max 96)")
    rows = (n + 7) // 8
    label = (r"drawtext=fontfile='%s':text='%%{eif\:floor(t+%g)\:d}.%%{eif\:mod(floor((t+%g)*10)\,10)\:d}'"
             r":x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.7" % (label_font(), a, a))
    phone = src.parent == PHONE
    keys = step >= 0.5 and abs(step / 0.5 - round(step / 0.5)) < 1e-6 and not src.name.startswith("dji_fly") and not phone
    # camera keyframes are every 0.5 s: decode only those when the step allows (about 10x faster)
    # phone clips are portrait: show the whole frame (180x320 tiles) with the 16:9 crop band lines every 10%
    size = "scale=180:320,drawgrid=w=iw:h=ih/10:t=1:c=white@0.35" if phone else "scale=320:180"
    vf = ("fps=1/%g:start_time=0," % step if not keys or step > 0.5 else "") + "%s,%s,tile=8x%d:padding=3" % (size, label, rows)
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-threads", "4"] + (["-skip_frame", "nokey"] if keys else ["-hwaccel", "auto"]) + ["-ss", "%.3f" % a, "-t", "%.3f" % (b - a + 0.01),
           "-i", str(src), "-vf", vf, "-frames:v", "1", "-update", "1", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True, **low_priority(idle=True))
    # the DJI HEVC stream logs harmless "PPS changed between slices" noise; judge by the output file
    err = [l for l in r.stderr.splitlines() if "PPS changed" not in l and "Last message repeated" not in l]
    if r.returncode or not out.exists():
        sys.exit("failed: " + " | ".join(err)[-300:])
    print(f"wrote {out} ({n} tiles, {src.name})")
    if err:
        print(" | ".join(err)[-200:])


if __name__ == "__main__":
    main()
