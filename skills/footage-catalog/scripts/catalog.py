#!/usr/bin/env python3
"""Catalog a folder of raw video footage so an agent can find and pick shots without watching it.

usage:
  catalog.py scan FOOTAGE_DIR CATALOG_DIR [--every 5]     metadata, frames, contact sheets, 16 kHz audio
  catalog.py transcribe CATALOG_DIR [--model small] [--language en] [--threads 4]
                                                         local speech-to-text with word timings (faster-whisper)
  catalog.py report CATALOG_DIR                          inventory.csv, catalog.csv, README.md, days/*.md, review.html
  catalog.py all FOOTAGE_DIR CATALOG_DIR [options]       scan + transcribe + report

The footage is only read, never changed. Everything is written under CATALOG_DIR:
  items/<clip>/meta.json, frames/t0005.0.jpg ..., sheet.jpg   per clip
  audio/<clip>.flac                                         16 kHz mono, for transcription
  transcripts/<clip>.json/.txt/.srt                         {"segments": [{"start", "end", "text", "words": [{"t", "w"}]}]}
  notes.json                                                optional per-clip notes you add (desc, rating, people, tags)
  inventory.csv, catalog.csv, README.md, days/, review.html  built by `report`

Every step is resumable: finished clips are skipped, so rerun after an interruption or after adding footage.
The job lowers its own priority (children inherit it). Create a file named PAUSE in CATALOG_DIR to pause it.
Needs ffmpeg + ffprobe on PATH and Pillow; `transcribe` also needs faster-whisper.
"""
import argparse, csv, datetime as dt, html, json, os, re, shutil, subprocess, sys, time, collections
from pathlib import Path

MEDIA = {".mp4", ".mov", ".m4v", ".mts", ".m2ts", ".avi", ".mkv", ".mxf", ".3gp", ".webm", ".lrv"}
SKIP_EXT = {".lrv"}          # GoPro/DJI low-res proxies: catalog the originals only
TONEMAP = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
           "zscale=t=bt709:m=bt709:r=tv,format=yuv420p")


# ---------------------------------------------------------------- helpers

def low_priority():
    """Lower this process's priority; ffmpeg children inherit it."""
    try:
        if os.name == "nt":
            import ctypes
            k = ctypes.windll.kernel32
            k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)      # BELOW_NORMAL_PRIORITY_CLASS
        else:
            os.nice(10)
    except Exception:
        pass


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def log(cat, *a):
    line = "%s %s" % (dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), " ".join(str(x) for x in a))
    print(line, flush=True)
    with open(cat / "catalog.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def wait_if_paused(cat):
    if (cat / "PAUSE").exists():
        log(cat, "paused (delete PAUSE to resume)")
        while (cat / "PAUSE").exists():
            time.sleep(15)
        log(cat, "resumed")


def need(tool):
    if not shutil.which(tool):
        sys.exit("%s is not on PATH; install FFmpeg first" % tool)


def hms(s):
    s = int(round(s or 0))
    return "%d:%02d:%02d" % (s // 3600, s // 60 % 60, s % 60) if s >= 3600 else "%d:%02d" % (s // 60, s % 60)


def iso6709(s):
    m = re.match(r"([+-]\d+(?:\.\d+)?)([+-]\d+(?:\.\d+)?)", s or "")
    return (float(m.group(1)), float(m.group(2))) if m else None


def media_files(footage, cat):
    out = []
    for p in sorted(footage.rglob("*")):
        if not p.is_file() or p.name.startswith(("._", ".")) or p.suffix.lower() not in MEDIA:
            continue
        if p.suffix.lower() in SKIP_EXT or cat in p.parents or any(x.startswith(".") for x in p.relative_to(footage).parts[:-1]):
            continue
        out.append(p)
    return out


def clip_ids(files, footage):
    """Clip id = file stem; when two files share a stem, prefix the folder path."""
    stems = collections.Counter(p.stem for p in files)
    ids = {}
    for p in files:
        if stems[p.stem] == 1:
            ids[p] = p.stem
        else:
            rel = p.relative_to(footage).with_suffix("")
            ids[p] = "__".join(rel.parts)
    return ids


# ---------------------------------------------------------------- scan

def probe(p):
    r = run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(p)])
    return json.loads(r.stdout or "{}")


def sheet(frames_dir, names, out, cols=4):
    from PIL import Image, ImageDraw
    names = names[:48]
    ims = [Image.open(frames_dir / n) for n in names]
    tw = 240
    th = max(int(im.height * tw / im.width) for im in ims)
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * tw, rows * th), (20, 20, 20))
    dr = ImageDraw.Draw(S)
    for i, (im, n) in enumerate(zip(ims, names)):
        im = im.resize((tw, int(im.height * tw / im.width)))
        x, y = (i % cols) * tw, (i // cols) * th
        S.paste(im, (x, y))
        t = float(n[1:-4])
        dr.text((x + 4, y + 4), "%d:%02d" % (t // 60, t % 60), fill=(255, 255, 0))
    S.save(out, quality=80)


def catalog_one(p, cid, footage, cat, every):
    item = cat / "items" / cid
    if (item / "meta.json").exists():
        return None
    tmp = item.with_name(cid + ".tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    (tmp / "frames").mkdir(parents=True)
    pr = probe(p)
    fmt = pr.get("format", {})
    tags = {k.lower(): v for k, v in (fmt.get("tags") or {}).items()}
    vs = [s for s in pr.get("streams", []) if s.get("codec_type") == "video" and s.get("disposition", {}).get("attached_pic") != 1]
    aus = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
    v = vs[0] if vs else {}
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(sd["rotation"])
    if not rot and (v.get("tags") or {}).get("rotate"):
        rot = int(v["tags"]["rotate"])
    w, h = v.get("width"), v.get("height")
    if rot % 180 and w and h:
        w, h = h, w
    try:
        num, den = (v.get("avg_frame_rate") or v.get("r_frame_rate") or "0/1").split("/")
        fps = round(float(num) / float(den), 3) if float(den) else None
    except Exception:
        fps = None
    hdr = v.get("color_transfer") in ("arib-std-b67", "smpte2084")
    gps = iso6709(tags.get("com.apple.quicktime.location.iso6709") or tags.get("location"))
    dur = float(fmt.get("duration") or v.get("duration") or 0)
    created = (tags.get("com.apple.quicktime.creationdate") or tags.get("creation_time")
               or dt.datetime.fromtimestamp(p.stat().st_mtime).isoformat(timespec="seconds"))
    meta = {
        "id": cid, "name": p.name, "path": str(p.relative_to(footage)).replace("\\", "/"),
        "size": p.stat().st_size, "created": created, "duration": round(dur, 3),
        "width": w, "height": h, "rotation": rot, "fps": fps, "codec": v.get("codec_name"),
        "pix_fmt": v.get("pix_fmt"), "hdr": hdr, "audio": bool(aus),
        "make": tags.get("com.apple.quicktime.make") or tags.get("make"),
        "model": tags.get("com.apple.quicktime.model") or tags.get("model"),
        "lat": round(gps[0], 5) if gps else None, "lon": round(gps[1], 5) if gps else None,
        "frames": [], "catalogued": dt.datetime.now().isoformat(timespec="seconds"),
    }
    if vs:
        # keyframes only, one every `every` s plus the first; HDR tone-mapped; timestamps from showinfo
        vf = "select='isnan(prev_selected_t)+gte(t-prev_selected_t\\,%g)'," % every + \
             (TONEMAP + "," if hdr else "") + "scale=480:-2,showinfo"
        r = run(["ffmpeg", "-nostdin", "-hide_banner", "-skip_frame", "nokey", "-i", str(p), "-map", "0:v:0",
                 "-vf", vf, "-fps_mode", "vfr", "-q:v", "4", str(tmp / "frames" / "%05d.jpg")])
        ts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]
        for f, t in zip(sorted((tmp / "frames").glob("*.jpg")), ts):
            n = "t%07.1f.jpg" % t
            f.rename(f.with_name(n))
            meta["frames"].append(n)
        if meta["frames"]:
            sheet(tmp / "frames", meta["frames"], tmp / "sheet.jpg")
    if aus and dur > 0.5:
        a = cat / "audio" / (cid + ".flac")
        a.parent.mkdir(parents=True, exist_ok=True)
        run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(p), "-map", "0:a:0", "-ac", "1",
             "-ar", "16000", "-c:a", "flac", str(a)])
        meta["audio_file"] = "audio/%s.flac" % cid if a.exists() else None
    (tmp / "probe.json").write_text(json.dumps(pr, indent=1), encoding="utf-8")
    (tmp / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
    if item.exists():
        shutil.rmtree(item)
    tmp.rename(item)
    return meta


def scan(footage, cat, every):
    need("ffmpeg"); need("ffprobe")
    footage, cat = footage.resolve(), cat.resolve()
    cat.mkdir(parents=True, exist_ok=True)
    cfg = cat / "config.json"
    conf = json.loads(cfg.read_text(encoding="utf-8")) if cfg.exists() else {}
    conf.update({"footage": str(footage), "every": every})
    cfg.write_text(json.dumps(conf, indent=1), encoding="utf-8")
    files = media_files(footage, cat)
    ids = clip_ids(files, footage)
    log(cat, "scan: %d media files in %s" % (len(files), footage))
    done = 0
    for i, p in enumerate(files, 1):
        wait_if_paused(cat)
        try:
            m = catalog_one(p, ids[p], footage, cat, every)
        except Exception as e:          # one bad file never stops the job
            log(cat, "ERROR", p.name, repr(e)[:300])
            continue
        if m:
            done += 1
            log(cat, "[%d/%d] %s %s %sx%s %s fps" % (i, len(files), m["name"], hms(m["duration"]), m["width"],
                                                   m["height"], m["fps"]))
    log(cat, "scan done: %d new, %d already catalogued" % (done, len(files) - done))


# ---------------------------------------------------------------- transcribe

def srt_ts(t):
    ms = int(round(t * 1000))
    return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


def pcm16k(path):
    """Decode with ffmpeg to 16 kHz mono float32 (avoids faster-whisper's PyAV decoder and its version clashes)."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(path), "-f", "f32le", "-ac", "1",
                          "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def transcribe(cat, model_name, language, threads):
    cat = cat.resolve()
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper is not installed: pip install faster-whisper")
    todo = [a for a in sorted((cat / "audio").glob("*.flac")) if not (cat / "transcripts" / (a.stem + ".json")).exists()]
    if not todo:
        log(cat, "transcribe: nothing to do")
        return
    (cat / "transcripts").mkdir(exist_ok=True)
    log(cat, "transcribe: %d clips with model %s" % (len(todo), model_name))
    model = WhisperModel(model_name, device="auto", compute_type="int8", cpu_threads=threads)
    for i, a in enumerate(todo, 1):
        wait_if_paused(cat)
        t0 = time.time()
        try:
            segs, info = model.transcribe(pcm16k(a), language=language, word_timestamps=True, vad_filter=True,
                                          condition_on_previous_text=False)
            out = []
            for s in segs:
                out.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                            "words": [{"t": round(w.start, 2), "w": w.word.strip()} for w in (s.words or [])]})
        except Exception as e:
            log(cat, "ERROR transcribing", a.name, repr(e)[:300])
            continue
        base = cat / "transcripts" / a.stem
        base.with_suffix(".json").write_text(json.dumps({"language": info.language, "segments": out},
                                                        ensure_ascii=False, indent=0), encoding="utf-8")
        base.with_suffix(".txt").write_text("".join("[%s] %s\n" % (hms(s["start"]), s["text"]) for s in out),
                                            encoding="utf-8")
        base.with_suffix(".srt").write_text("".join("%d\n%s --> %s\n%s\n\n" % (k, srt_ts(s["start"]), srt_ts(s["end"]), s["text"])
                                                    for k, s in enumerate(out, 1)), encoding="utf-8")
        log(cat, "[%d/%d] %s: %d segments in %.0fs" % (i, len(todo), a.stem, len(out), time.time() - t0))


# ---------------------------------------------------------------- report

INV_FIELDS = ["name", "id", "path", "dur", "fps", "width", "height", "rotation", "hdr", "codec", "audio", "created",
              "make", "model", "lat", "lon", "size"]
CAT_FIELDS = INV_FIELDS + ["day", "rating", "people", "tags", "desc", "contact_sheet", "transcript"]


def load(cat):
    notes_p = cat / "notes.json"
    notes = json.loads(notes_p.read_text(encoding="utf-8")) if notes_p.exists() else {}
    rows = []
    for m in sorted((cat / "items").glob("*/meta.json")):
        d = json.loads(m.read_text(encoding="utf-8"))
        d["dur"] = d["duration"]
        d["day"] = (d.get("created") or "")[:10]
        tj = cat / "transcripts" / (d["id"] + ".json")
        d["transcript"] = " ".join(s["text"] for s in json.loads(tj.read_text(encoding="utf-8"))["segments"]) if tj.exists() else ""
        d["has_transcript"] = tj.exists()
        d["contact_sheet"] = "items/%s/sheet.jpg" % d["id"] if (m.parent / "sheet.jpg").exists() else ""
        n = notes.get(d["id"]) or notes.get(d["name"]) or {}
        d["rating"] = n.get("rating", "")
        d["people"] = "; ".join(n.get("people", []))
        d["tags"] = "; ".join(n.get("tags", []))
        d["desc"] = n.get("desc", "")
        rows.append(d)
    rows.sort(key=lambda r: (r.get("created") or "", r["name"]))
    return rows


def report(cat):
    cat = cat.resolve()
    rows = load(cat)
    if not rows:
        sys.exit("no catalogued clips in %s; run scan first" % cat)
    conf = json.loads((cat / "config.json").read_text(encoding="utf-8")) if (cat / "config.json").exists() else {}
    for name, fields in (("inventory.csv", INV_FIELDS), ("catalog.csv", CAT_FIELDS)):
        with open(cat / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
    by_day = collections.defaultdict(list)
    for r in rows:
        by_day[r["day"] or "undated"].append(r)
    (cat / "days").mkdir(exist_ok=True)
    for day, rs in by_day.items():
        out = ["# %s: %d clips, %s" % (day, len(rs), hms(sum(r["dur"] or 0 for r in rs))), ""]
        for r in rs:
            stars = "★" * int(r["rating"]) if str(r["rating"]).isdigit() else ""
            out += ["## %s  %s %s" % (r["name"], (r.get("created") or "")[11:19], stars),
                    "- %s, %sx%s, %s fps%s, %s%s" % (hms(r["dur"]), r["width"], r["height"], r["fps"],
                                                   " HDR" if r["hdr"] else "", r.get("model") or r.get("make") or "unknown camera",
                                                   "" if r["audio"] else ", no audio"),
                    "- File: `%s`" % r["path"]]
            if r["desc"]:
                out.append("- " + r["desc"] + (" (people: %s)" % r["people"] if r["people"] else ""))
            if r["contact_sheet"]:
                out.append("- ![sheet](../%s)" % r["contact_sheet"])
            if r["transcript"]:
                out.append("- Said: " + r["transcript"][:800] + ("…" if len(r["transcript"]) > 800 else ""))
            out.append("")
        (cat / "days" / (day + ".md")).write_text("\n".join(out), encoding="utf-8")
    tot = sum(r["dur"] or 0 for r in rows)
    shape = collections.Counter("%sx%s %s fps%s" % (r["width"], r["height"], r["fps"], " HDR" if r["hdr"] else "") for r in rows)
    cams = collections.Counter(r.get("model") or r.get("make") or "unknown" for r in rows)
    untx = sum(1 for r in rows if r["audio"] and not r["has_transcript"])
    readme = ["# Footage catalog", "",
              "%d clips, %s, %.1f GB, from `%s`. The footage is untouched; this folder holds metadata, frames, "
              "contact sheets, 16 kHz audio and transcripts." % (len(rows), hms(tot), sum(r["size"] for r in rows) / 1e9,
                                                                 conf.get("footage", "?")), "",
              "- `inventory.csv`: one row per clip (technical metadata). `catalog.csv`: the same plus notes and transcript text.",
              "- `days/`: one page per day with contact sheets and what was said. `review.html`: browse and search everything.",
              "- `transcripts/<clip>.json`: segments with word timings (`t` = word start in clip seconds).",
              "- Frame and contact-sheet times are keyframes about every %ss: treat them as ±%ss." % (conf.get("every", 5), conf.get("every", 5)),
              "" if not untx else "- %d clips with audio have no transcript yet (run `transcribe`)." % untx, "",
              "## Days", ""]
    readme += ["- [%s](days/%s.md): %d clips, %s" % (d, d, len(rs), hms(sum(r["dur"] or 0 for r in rs))) for d, rs in sorted(by_day.items())]
    readme += ["", "## Formats", ""] + ["- %s: %d" % (k, n) for k, n in shape.most_common()]
    readme += ["", "## Cameras", ""] + ["- %s: %d" % (k, n) for k, n in cams.most_common()]
    (cat / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")
    cards = []
    for r in rows:
        text = " ".join(str(r.get(k) or "") for k in ("name", "created", "model", "desc", "people", "tags", "transcript"))
        stars = " " + "★" * int(r["rating"]) if str(r["rating"]).isdigit() else ""
        cards.append('<div class="c" data-t="%s"><b>%s</b> %s · %s · %sx%s %s fps%s<br><code>%s</code>%s%s<p>%s</p></div>' % (
            html.escape(text.lower()), html.escape(r["name"]), html.escape((r.get("created") or "")[:19].replace("T", " ")),
            hms(r["dur"]), r["width"], r["height"], r["fps"], stars, html.escape(r["path"]),
            "<br><i>%s</i>" % html.escape(r["desc"]) if r["desc"] else "",
            '<br><img loading="lazy" src="%s">' % html.escape(r["contact_sheet"]) if r["contact_sheet"] else "",
            html.escape(r["transcript"][:500])))
    (cat / "review.html").write_text("""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Footage catalog</title>
<style>body{font:14px sans-serif;background:#111;color:#ddd;margin:16px}input{width:min(420px,100%%);padding:6px;font-size:15px}
.c{border-bottom:1px solid #333;padding:10px 0}img{max-width:100%%;width:960px;margin-top:6px}code{color:#9cf}p,i{color:#aaa;max-width:960px}</style>
<h2>Footage catalog (%d clips, %s)</h2><input id=q placeholder="search name, date, camera, notes, words said..." oninput="
var q=this.value.toLowerCase();for(const c of document.querySelectorAll('.c'))c.style.display=c.dataset.t.includes(q)?'':'none'">
%s""" % (len(rows), hms(tot), "\n".join(cards)), encoding="utf-8")
    log(cat, "report: %d clips, %s, %d days" % (len(rows), hms(tot), len(by_day)))


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("scan", "all"):
        s = sub.add_parser(name)
        s.add_argument("footage", type=Path)
        s.add_argument("catalog", type=Path)
        s.add_argument("--every", type=float, default=5.0, help="seconds between catalog frames (default 5)")
    for name in ("transcribe", "all"):
        s = sub.choices.get(name) or sub.add_parser(name)
        if name == "transcribe":
            s.add_argument("catalog", type=Path)
        s.add_argument("--model", default="small", help="faster-whisper model (tiny/base/small/medium/large-v3)")
        s.add_argument("--language", default=None, help="language code, e.g. en (default: detect per clip)")
        s.add_argument("--threads", type=int, default=max(1, (os.cpu_count() or 4) // 2))
        s.add_argument("--no-transcribe", action="store_true", help=argparse.SUPPRESS if name == "transcribe" else "skip speech-to-text")
    s = sub.add_parser("report")
    s.add_argument("catalog", type=Path)
    a = ap.parse_args()
    low_priority()
    if a.cmd in ("scan", "all"):
        scan(a.footage, a.catalog, a.every)
    if a.cmd == "transcribe" or (a.cmd == "all" and not a.no_transcribe):
        transcribe(a.catalog, a.model, a.language, a.threads)
    if a.cmd in ("report", "all"):
        report(a.catalog)


if __name__ == "__main__":
    main()
