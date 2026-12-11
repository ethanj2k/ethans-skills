#!/usr/bin/env python3
"""Turn a read-along YouTube video into narrated audiobook parts with ElevenLabs.

    audiobook.py transcript URL WORKDIR      raw caption text -> WORKDIR/transcript-raw.txt
    audiobook.py voices                      list the account's voices (name, id, accent)
    audiobook.py build BOOK.py WORKDIR       narrate and mix every part -> WORKDIR/out/
    audiobook.py check BOOK.py WORKDIR       transcribe each part back and diff it with the script

Needs yt-dlp (transcript) and ffmpeg/ffprobe (build). The ElevenLabs key is
ELEVENLABS_API_KEY from the key file ($ELEVENLABS_KEY_FILE, default
~/.config/elevenlabs/credentials.env), else the environment.
Clips are cached in WORKDIR/cache, so re-runs only pay for lines that changed.
Standard library only.
"""

import difflib
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import textwrap
import urllib.error
import urllib.request
import uuid
from pathlib import Path

API = "https://api.elevenlabs.io/v1"
KEY_FILE = Path(os.environ.get("ELEVENLABS_KEY_FILE")
                or Path.home() / ".config" / "elevenlabs" / "credentials.env").expanduser()
MODEL = "eleven_v4"

LINE_GAP = 0.5
JOIN_GAP = 0.15
BED_LEAD = 1.6  # a bed starts this long before the line before it ends
BED_FADE_IN = 2.2
BED_SOLO = 1.4  # how long a bed plays on its own before the next line
BED_GAIN = 0.55
HIT_GAIN = 0.5
SONG_GAIN = 0.5  # a song that plays on its own, then fades under the next line
BGM_GAIN = 0.2  # a song playing under the narration


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def api_key():
    # The key file wins: a shell may already export a different account's key.
    if KEY_FILE.exists():
        for line in KEY_FILE.read_text().splitlines():
            key, sep, value = line.strip().partition("=")
            if sep and key.strip() == "ELEVENLABS_API_KEY":
                return value.strip().strip("'\"")
    if os.environ.get("ELEVENLABS_API_KEY"):
        return os.environ["ELEVENLABS_API_KEY"]
    fail(f"no ElevenLabs key: set ELEVENLABS_API_KEY in {KEY_FILE}")


def request(path, body=None, headers=None, method=None):
    headers = {"xi-api-key": api_key(), **(headers or {})}
    if isinstance(body, dict):
        body = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(f"{API}{path}", data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=600) as res:
            return res.read()
    except urllib.error.HTTPError as err:
        fail(f"{path}: {err.code} {err.read().decode(errors='replace')[:300]}")


# --- transcript ---------------------------------------------------------------

def vtt_text(path):
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or "-->" in line or line.startswith(("WEBVTT", "Kind:", "Language:")) or line.isdigit():
            continue
        line = re.sub(r"<[^>]+>", "", line).strip()
        if line and (not out or line != out[-1]):  # auto captions roll each line twice
            out.append(line)
    return " ".join(out)


def transcript(url, workdir):
    subs = workdir / "subs"
    subs.mkdir(parents=True, exist_ok=True)
    base = ["yt-dlp", "--no-update", "--skip-download", "--write-auto-subs", "--write-subs",
            "--sub-langs", "en.*", "--sub-format", "vtt", "--print", "title", "--no-simulate",
            "-o", str(subs / "%(id)s.%(ext)s")]
    # YouTube often refuses anonymous requests; browser cookies plus a JS
    # runtime for its signature challenge get through.
    attempts = [[]] + [
        ["--cookies-from-browser", browser, "--js-runtimes", "node", "--remote-components", "ejs:github"]
        for browser in ("chrome", "chromium", "firefox", "edge", "safari")
    ]
    title, errors = None, []
    for extra in attempts:
        run = subprocess.run(base + extra + [url], capture_output=True, text=True)
        if run.returncode == 0 and list(subs.glob("*.vtt")):
            title = run.stdout.strip().splitlines()[0] if run.stdout.strip() else ""
            break
        errors.append(run.stderr.strip().splitlines()[-1:] or ["?"])
    if title is None:
        fail("yt-dlp got no captions: " + " | ".join(e[0] for e in errors))
    vtts = sorted(subs.glob("*.vtt"))
    # en-orig is the untranslated auto caption track; prefer a real subtitle track.
    vtt = next((v for v in vtts if not re.search(r"\.en-\w+\.vtt$", v.name)), None) \
        or next((v for v in vtts if "en-orig" in v.name), vtts[0])
    text = vtt_text(vtt)
    dest = workdir / "transcript-raw.txt"
    dest.write_text(f"{title}\n{url}\n\n{textwrap.fill(text, 100)}\n")
    print(json.dumps({"title": title, "file": str(dest), "captions": vtt.name, "words": len(text.split())}))


# --- voices -------------------------------------------------------------------

def voices():
    data = json.loads(request("/voices"))
    for v in sorted(data["voices"], key=lambda v: (v.get("category") != "professional", v["name"])):
        labels = v.get("labels") or {}
        print(json.dumps({"name": v["name"], "id": v["voice_id"], "category": v.get("category"),
                          "accent": labels.get("accent"), "gender": labels.get("gender")}))


# --- build --------------------------------------------------------------------

class Book:
    def __init__(self, path, workdir):
        spec = importlib.util.spec_from_file_location("book", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.parts, self.sfx = mod.PARTS, getattr(mod, "SFX", {})
        self.music = getattr(mod, "MUSIC", {})
        self.title = mod.TITLE
        self.voice = mod.VOICE
        self.voices = getattr(mod, "VOICES", {})
        self.artist = getattr(mod, "ARTIST", "")
        self.cache = workdir / "cache"
        self.out = workdir / "out"
        self.songs = workdir / "music"  # <key>.mp3 for each MUSIC cue, already cut to its start point
        self.cache.mkdir(parents=True, exist_ok=True)
        self.out.mkdir(parents=True, exist_ok=True)

    def fetch(self, path, body, dest):
        if not dest.exists():
            dest.write_bytes(request(path, body))
        return dest

    def say(self, text, voice):
        body = {"text": text, "model_id": MODEL}
        key = hashlib.sha1(json.dumps([voice, body]).encode()).hexdigest()[:16]
        return self.fetch(f"/text-to-speech/{voice}?output_format=mp3_44100_128", body, self.cache / f"tts-{key}.mp3")

    def effect(self, name):
        prompt, seconds, _ = self.sfx[name]
        key = hashlib.sha1(prompt.encode()).hexdigest()[:8]
        return self.fetch("/sound-generation", {"text": prompt, "duration_seconds": seconds, "prompt_influence": 0.5},
                          self.cache / f"sfx-{name}-{seconds}-{key}.mp3")

    def part_file(self, n):
        return self.out / f"{self.title} - Part {n}.mp3"


def duration(path):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]))


def timeline(book, items):
    """Place every clip: returns (voice, effects) lists of (clip, start, fade_in, gain, length, fade_out)."""
    voice, effects = [], []
    t = 0.0  # when the next line may start
    last_end = 0.0
    background = {}  # key -> start of a song playing under the narration
    voice_id = book.voice
    for item in items:
        kind = item[0]
        if kind == "voice":
            voice_id = book.voices[item[1]]
        elif kind in ("say", "join"):
            if kind == "join":
                t = last_end + JOIN_GAP
            clip = book.say(item[1], item[2] if len(item) > 2 else voice_id)
            length = duration(clip)
            voice.append((clip, t, 0, 1.0, length, 0.15))
            last_end = t + length
            t = last_end + LINE_GAP
        elif kind == "pause":
            t = last_end + item[1]
        elif kind == "bgm":
            background[item[1]] = t
        elif kind == "bgm_end":
            song, begin = book.songs / f"{item[1]}.mp3", background.pop(item[1])
            fade = book.music[item[1]][2]
            length = min(t + fade - begin, duration(song))
            effects.append((song, begin, 1.0, BGM_GAIN, length, fade))
        elif kind == "music":
            song = book.songs / f"{item[1]}.mp3"
            _, solo, fade = book.music[item[1]]
            start = last_end + 0.3
            length = min(solo + fade, duration(song))
            effects.append((song, start, 0.3, SONG_GAIN, length, fade))
            t = start + solo
        elif kind == "sfx":
            clip = book.effect(item[1])
            length = duration(clip)
            if book.sfx[item[1]][2] == "bed":
                start = max(last_end - BED_LEAD, 0)
                effects.append((clip, start, BED_FADE_IN, BED_GAIN, length, min(2.5, length / 2)))
                t = last_end + BED_SOLO
            else:
                start = last_end + 0.2
                effects.append((clip, start, 0.02, HIT_GAIN, length, min(2.5, length / 2)))
                t = start + min(length, 1.6)
        else:
            fail(f"unknown cue {item!r}")
    if background:
        fail(f"background songs never ended: {list(background)}")
    return voice, effects


def build_part(book, n, items):
    voice, effects = timeline(book, items)
    inputs, filters = [], []
    for i, (clip, start, fade_in, gain, length, fade_out) in enumerate(voice + effects):
        inputs += ["-i", str(clip)]
        filters.append(
            f"[{i}:a]atrim=0:{length},aresample=44100,aformat=channel_layouts=stereo,volume={gain},"
            f"afade=t=in:d={fade_in},afade=t=out:st={length - fade_out}:d={fade_out},"
            f"adelay={int(start * 1000)}:all=1[c{i}]"
        )
    nv = len(voice)
    fx = [nv + i for i, e in enumerate(effects) if e[0].parent != book.songs]
    songs = [nv + i for i, e in enumerate(effects) if e[0].parent == book.songs]
    buses = ["[voice]"]
    filters.append("".join(f"[c{i}]" for i in range(nv)) + f"amix=inputs={nv}:normalize=0,asplit=3[voice][key1][key2]")
    # Duck the effects under the narration so they sit behind it, and songs
    # much harder: a mastered song is far louder than an effect.
    if fx:
        filters.append("".join(f"[c{i}]" for i in fx) + f"amix=inputs={len(fx)}:normalize=0[fx]")
        filters.append("[fx][key1]sidechaincompress=threshold=0.03:ratio=5:attack=80:release=700[fxd]")
        buses.append("[fxd]")
    else:
        filters.append("[key1]anullsink")
    if songs:
        filters.append("".join(f"[c{i}]" for i in songs) + f"amix=inputs={len(songs)}:normalize=0[songs]")
        filters.append("[songs][key2]sidechaincompress=threshold=0.004:ratio=20:attack=60:release=900[songsd]")
        buses.append("[songsd]")
    else:
        filters.append("[key2]anullsink")
    filters.append("".join(buses) + f"amix=inputs={len(buses)}:normalize=0,apad=pad_dur=1.5,loudnorm=I=-16:TP=-1.5[out]")
    dest = book.part_file(n)
    subprocess.run(
        ["ffmpeg", "-nostdin", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[out]", "-ar", "44100", "-b:a", "128k", "-metadata", f"title={book.title} - Part {n}",
         "-metadata", f"artist={book.artist}", "-metadata", f"track={n}", str(dest)],
        check=True,
    )
    return {"file": str(dest), "minutes": round(duration(dest) / 60, 1), "mb": round(dest.stat().st_size / 1e6, 1)}


def build(book_path, workdir):
    book = Book(book_path, workdir)
    for n, items in enumerate(book.parts, 1):
        print(json.dumps({"part": n, **build_part(book, n, items)}))


# --- check --------------------------------------------------------------------

def stt(path):
    boundary = uuid.uuid4().hex
    body = b"".join([
        f'--{boundary}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\nscribe_v1\r\n'.encode(),
        f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{path.name}"\r\n'
        f"Content-Type: audio/mpeg\r\n\r\n".encode(),
        path.read_bytes(),
        f"\r\n--{boundary}--\r\n".encode(),
    ])
    return json.loads(request("/speech-to-text", body, {"Content-Type": f"multipart/form-data; boundary={boundary}"}))["text"]


def words(text):
    text = re.sub(r"\[[^\]]*\]", " ", text.lower()).replace("-", " ")
    return re.sub(r"[^a-z0-9' ]", " ", text).split()


def check(book_path, workdir):
    """Print each part's match ratio and every stretch the narration got wrong,
    then any sound effect with speech in it."""
    book = Book(book_path, workdir)
    for n, items in enumerate(book.parts, 1):
        heard = words(stt(book.part_file(n)))
        wanted = words(" ".join(i[1] for i in items if i[0] in ("say", "join")))
        sm = difflib.SequenceMatcher(None, wanted, heard, autojunk=False)
        diffs = [{"op": op, "script": " ".join(wanted[a:b]), "heard": " ".join(heard[c:d])}
                 for op, a, b, c, d in sm.get_opcodes() if op != "equal"]
        print(json.dumps({"part": n, "match": round(sm.ratio(), 3), "diffs": diffs}))
    for name in book.sfx:
        speech = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", stt(book.effect(name))).strip()
        if len(speech.split()) > 2:
            print(json.dumps({"sfx_with_speech": name, "heard": speech[:120]}))


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
    elif args[0] == "transcript" and len(args) == 3:
        transcript(args[1], Path(args[2]).resolve())
    elif args[0] == "voices":
        voices()
    elif args[0] == "build" and len(args) == 3:
        build(Path(args[1]).resolve(), Path(args[2]).resolve())
    elif args[0] == "check" and len(args) == 3:
        check(Path(args[1]).resolve(), Path(args[2]).resolve())
    else:
        fail(f"bad arguments; see {Path(__file__).name} --help")


if __name__ == "__main__":
    main()
