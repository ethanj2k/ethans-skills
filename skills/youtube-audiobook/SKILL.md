---
name: youtube-audiobook
description: Turn a YouTube read-along or storybook video into a narrated audiobook in one of your ElevenLabs voices — transcribe the video, strip the non-book chatter, fix the caption errors, add emotion cues and sound effects, record it in 4–5 minute MP3 parts, then save the files or email them. Use when given a YouTube link and asked to make an audiobook, read-along, story audio or Toniebox audio from it, or to re-record one in another voice.
---

# YouTube audiobook

## Requirements

- **Python 3.9+** (standard library only).
- **yt-dlp** on PATH (recent; YouTube changes often, so update it when a
  download fails), plus **Node.js** for its JS runtime and a browser signed in
  to YouTube for cookies (Chrome, Chromium, Firefox, Edge or Safari).
- **FFmpeg and ffprobe** on PATH.
- **An ElevenLabs account** with an API key that can use text to speech, sound
  effects and speech to text (`scribe_v1`), and the voices you want to narrate
  with (your own clones or library voices). The `eleven_v4` model is used for
  the delivery tags.
- Optional: the `tonie-upload` skill in this repo, to put the parts on a
  Creative Tonie.

Make audiobooks only for your own personal listening, from books you own or
have the rights to use.

## Usage

`scripts/audiobook.py` does the mechanical work. Run it with the path to this
skill's folder:

```bash
python3 <skill-dir>/scripts/audiobook.py transcript <url> <workdir>
python3 <skill-dir>/scripts/audiobook.py voices
python3 <skill-dir>/scripts/audiobook.py build <workdir>/book.py <workdir>
python3 <skill-dir>/scripts/audiobook.py check <workdir>/book.py <workdir>
```

It reads `ELEVENLABS_API_KEY` from a key file first (`$ELEVENLABS_KEY_FILE`,
default `~/.config/elevenlabs/credentials.env`, one `ELEVENLABS_API_KEY=...`
line), then from the environment. The file wins so that a shell exporting a
different account's key (without your voices) doesn't take over. It never
prints the key. If there's no key, ask the user for it through your agent's
secret-handling tool if it has one; never have them paste it into chat, and
never print, echo or commit it. Every clip is
cached in `<workdir>/cache`, so a rebuild after an edit only pays for the
lines and effects that changed. To redo one, delete its cache file.

## Inputs

- **YouTube link.** Required.
- **Voice.** A voice name ("Sam", "Alex - Instant"), an id, or two voices
  to take turns. Run `voices` and match the name. If none was given, or the
  name fits more than one, ask. Never guess.
- **Destination.** `file` (a folder: the one the user named, else
  `<workdir>/out`) or `email` (an address). If none was given, ask.

Use a fresh workdir per book, such as `~/audiobooks/<slug>/`.

## Steps

1. **Transcribe.** Run `transcript`. It tries yt-dlp without login first,
   then with browser cookies and a JS runtime, which YouTube often demands. It
   writes `transcript-raw.txt`: one run-on block of lowercase caption text.
2. **Strip what isn't the book.** Remove the reader's greeting, plugs ("buy
   this book", "go and see the movie"), page-turn chatter, like/subscribe and
   sign-offs. Keep only the book's own words.
3. **Fix the script.** Auto captions mishear things, so read it all for sense:
   - character and place names (look up the real spelling: captions turn
     unusual names into ordinary words);
   - garbled phrases, missing words and run-together sentences;
   - punctuation, paragraphs and quotation marks.

   Keep the author's wording. Use the spelling the user prefers (ask if
   unsure; default to the book's own). Save the
   result as `transcript-clean.txt`. If the user only asked for the
   transcript, stop here and show it.
4. **Write `book.py`.** Copy `example-book.py` from this folder; its
   docstring lists every cue.
   - **Lines.** About one paragraph per `say`, with ElevenLabs v4 delivery
     tags where the story calls for them: `[excited]`, `[worried]`, `[sad]`,
     `[whispers]`, `[laughs]`, `[sighs]`, `[gasps]`, `[tense]`, `[warmly]`.
     Use one or two per line, not on every sentence.
   - **Accents.** A cloned voice keeps its own accent for narration, so
     never put an accent tag on narration. A character's quote may have one
     ("[strong American Southern accent]"). Split it into its own `join` cue
     so the tag can't carry into the narration.
   - **Pronunciation.** Respell any word the voice gets wrong (phonetic
     spellings such as "Dye-no-co" or "May-ter" for names it blurs).
   - **Sound effects.** Add one wherever the story has a sound worth hearing:
     a crowd, engines, a crash, waves, a phone. Use about one every paragraph
     or two. Make it a `bed` for an ambience that fades up under the end of a
     line, or a `hit` for a short sound after it. Keep prompts concrete, and
     add "no voices" to any scene with people in it, or the generator invents
     mumbling.
   - **Parts.** Split the book into parts of about 4–5 minutes (roughly 550–
     700 words each, less for a fast voice). End each part at a scene break
     or cliffhanger. Open each part with "[warmly] <Title>. Part N."
   - **Two voices.** Hand over with `("voice", name)` every scene or so
     (100–250 words), never mid-paragraph.
   - **Music.** Only if the user supplies songs. Cut each one to its start
     with ffmpeg into `<workdir>/music/<key>.mp3`.
5. **Build.** Run `build`. It prints each part's minutes and MB. If a part
   lands well outside 4–5 minutes, move a paragraph across the break and
   rebuild.
6. **Check.** Run `check`. It transcribes every part back and diffs it with
   the script, then flags any effect with speech in it. Ignore spelling noise
   (tyres/tires, numbers as digits). Fix real problems and rebuild:
   - a skipped or garbled word: reword the line;
   - a misheard name: respell it;
   - a talking effect: change its prompt.

   Repeat until the diffs are only noise. Then tell the user that you
   checked the audio by transcription, not by listening.
7. **Deliver.**
   - **file:** copy `<workdir>/out/<Title> - Part N.mp3` to the folder, then
     link each file in the reply.
   - **email:** asking for email is the go-ahead to send this one email.
     Use whatever email tool your agent has (a Gmail/Outlook connector, or a
     send-email skill) and attach the parts. Most providers cap an email at
     20–25 MB, and a 5-minute part is about 5 MB, so send four parts or fewer
     per email. If no email tool is available, save the files and say the
     email couldn't be sent from here.

   Unless the parts are already headed for a Tonie, mention that the
   `tonie-upload` skill can put them on a Creative Tonie.

## Report

List each part with its length, the voice or voices, the cleanup done (what
was cut, which names were fixed), the sound effects used and anything `check`
caught and fixed.
