---
name: tonie-upload
description: Put audio on one of your Creative Tonies (Toniebox) as new chapters, through the Toniecloud API. Takes an audio file, or a YouTube link that becomes either the video's own audio or a narrated audiobook (via the youtube-audiobook skill). Use when given an audio file (mp3, m4a, wav, ogg, flac…) or a YouTube link and asked to add, upload, send or put it on a Tonie, or to list the Creative Tonies and what's on them.
---

# Tonie upload

## Requirements

- **Python 3.9+** (standard library only; Linux, macOS or Windows).
- **A my.tonies.com account** with at least one Creative Tonie, and the
  account's Terms of Use for uploads accepted once on the website.
- For YouTube links: **yt-dlp** on PATH, **Node.js** (yt-dlp's JS runtime),
  a browser signed in to YouTube for cookies, and **FFmpeg** (for `-x` audio
  extraction).
- Optional: **ffprobe** to check lengths before uploading, and the
  `youtube-audiobook` skill in this repo for narrated audiobooks.

## Usage

`scripts/tonies.py` does the work. Run it with the path to this skill's folder:

```bash
python3 <skill-dir>/scripts/tonies.py list
python3 <skill-dir>/scripts/tonies.py upload <file> --tonie "<name>" [--title "<chapter title>"]
python3 <skill-dir>/scripts/tonies.py status --tonie "<name>"
```

All output is JSON. `--tonie` takes the Tonie's name, a unique part of it, or
its id.

## Steps

1. **Get the audio.** The input is an audio file or a YouTube link.
   - **Audio file:** use the path the user gave or the attachment path in the
     message. Don't convert it: the cloud transcodes mp3, m4a, aac, wav, ogg,
     opus, flac and wma itself.
   - **YouTube link:** unless the user already said which, ask whether they
     want:
     - **Direct audio:** the video's own soundtrack as one chapter. See
       [Direct audio](#direct-audio).
     - **Audiobook:** the story re-read in one of the user's ElevenLabs voices,
       with the chatter cut, the captions fixed and sound effects added, in
       4–5 minute parts. Follow the `youtube-audiobook` skill (in this repo,
       `skills/youtube-audiobook`) with destination `file`, then upload every
       part from its `out/` folder in order, one chapter each, titled
       `<Title> - Part N`. That skill asks for the voice.
2. **Pick the Tonie.** Run `list`. If the user named one, match it. If not,
   or the name fits more than one, ask which one, and show the minutes and
   chapters each has left. Several Tonies can share a name ("Creative
   Tonie"): tell those apart by their chapter titles, and pass the chosen
   one's `id` to `--tonie`. Never guess.
3. **Check it fits.** A Creative Tonie holds 90 minutes and 250 chapters. If
   the file (or all the audiobook's parts together) is longer than
   `minutesRemaining` (check with `ffprobe` when it's
   installed), say so and ask rather than uploading. The cloud would drop the
   chapter after transcoding.
4. **Upload.** Run `upload`. The chapter title defaults to the file name
   without its extension; pass `--title` when the user gave one or the file
   name is ugly (`IMG_1234`, a uuid). Titles max out at 128 characters.
5. **Report** the Tonie, the chapter title and what's left on it. The Tonie
   transcodes for a minute or two afterwards. The Toniebox picks up the new
   chapter the next time the Tonie is placed on it with Wi-Fi. If the user
   wants confirmation, run `status` and check `transcoding` is false and
   `transcodingErrors` is empty.

## Direct audio

Check the length first: a video over 90 minutes can never fit, and one over
`minutesRemaining` won't fit this Tonie.

```bash
mkdir -p <dir> && cd <dir>
Y="--no-update --cookies-from-browser chrome --js-runtimes node --remote-components ejs:github"
yt-dlp $Y --print "%(title)s|%(duration)s" --skip-download <url>   # duration in seconds
yt-dlp $Y -x --audio-format mp3 --audio-quality 128K -o "%(title)s.%(ext)s" <url>
```

YouTube refuses requests without cookies and a JS runtime ("This video is
not available"). In zsh, write the flags out instead of using `$Y`, which
zsh won't split. If Chrome isn't signed in on the machine, use
`firefox` or `chromium`. `-x` needs ffmpeg; without it, use
`-f "bestaudio[ext=m4a]/bestaudio"` and no conversion. Use a new empty folder,
upload the file, and title the chapter with the video's title, minus clutter
like "// Read Along by …" or "(Official Video)", within 128 characters.

Never delete or reorder chapters, or change a Tonie's name or settings,
unless asked. This skill only appends.

## Login

The script reads `TONIES_USERNAME` and `TONIES_PASSWORD` (the my.tonies.com
login) from the environment, then from `~/.config/tonies/credentials.env`.
If it says there is no login, set it up:

1. If your agent has a secret store with `TONIES_USERNAME` and
   `TONIES_PASSWORD` saved, use those.
2. Otherwise ask the user for the email and password through the agent's
   secret-handling tool, not in the chat. If there's no such tool, ask the
   user to create the file themselves:
   ```
   TONIES_USERNAME=you@example.com
   TONIES_PASSWORD=...
   ```
3. Store them in `~/.config/tonies/credentials.env` (readable only by the
   user: `chmod 600` on Linux/macOS). Never print, echo or commit them.

A 409 on upload means the account hasn't accepted the Terms of Use for
uploads. The user has to accept them once at my.tonies.com; don't accept them
on their behalf.
