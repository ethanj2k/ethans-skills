# auto-editor: automatic silence and motion cutting with NLE export

- **Author:** WyattBlue and contributors (public domain / Unlicense; now written in Nim)
- **Sources:** https://github.com/WyattBlue/auto-editor ; option reference https://auto-editor.com/ref/options (v31.x)
- **Type:** CLI tool + docs
- **Why it is well regarded:** It is the most mature open-source "first pass" cutter. It removes dead air or still sections by audio loudness or motion, and **exports an editable timeline** (Premiere, Resolve, FCP, Shotcut, Kdenlive), not just a rendered file. It superseded the older jumpcutter script in practice.

## Core options
- `--edit METHOD` (default `audio:threshold=0.04,stream=all`, i.e. a **4% loudness threshold**)
  - `--edit audio:0.03` or `--edit audio:-19dB` (dB is case-sensitive)
  - `--edit motion:threshold=0.02` cuts sections with under 2% motion. Useful for static GoPro or doorbell-style footage.
  - Combine: `--edit "(or audio:0.03 motion:0.06)"`. Per-track: `--edit "(or audio:stream=0 audio:threshold=10%,stream=1)"`
  - `--edit 1` keeps everything; `--edit 0` cuts everything.
- `--margin 0.2s` (default) pads kept sections. Asymmetric: `--margin 0.3s,1.5sec`.
- `--smooth MINCUT,MINCLIP` (default `0.2s,0.1s`) removes tiny cuts and clips. `--smooth 0` disables it.
- Actions: `--when-inactive` / `--when-silent` (default `cut`), `--when-active` / `--when-normal` (default `nil`). Actions include speed changes: `--when-silent speed:4` fast-forwards dead air instead of cutting it.
- Extra label classes: `--edit:2 audio:-12dB --when:2 speed:1.5`. Higher labels win on overlap.
- Manual overrides: `--cut START,STOP`, `--keep START,STOP` (aliases `--cut-out`, `--add-in`), `--set-speed`, `--set-action nil,0,5sec`.
- `--transition dissolve:0.5s[:MINCUT]`, `--stats` to preview statistics only, `--no-cache`.

## Commands
```bash
auto-editor talk.mp4                                  # silence-cut, renders talk_ALTERED.mp4
auto-editor talk.mp4 --margin 0.15s,0.3s --edit audio:-30dB
auto-editor gopro.mp4 --edit motion:threshold=0.02 --when-inactive speed:8   # time-lapse the boring bits
auto-editor talk.mp4 --export resolve        # or premiere | final-cut-pro | shotcut | kdenlive | clip-sequence
auto-editor talk.mp4 --when-active cut --when-inactive nil   # inspect what would be removed
```
auto-editor also documents its own timeline JSON formats (v1, v2, v3 at auto-editor.com/docs) and a range syntax. These let you drive it from your own selector, or read its decisions as an intermediate EDL.

## Tips
- Use it as a **pre-pass**: export to Resolve or FCPXML, then do the creative edit. Or read its timeline JSON as the "speech present" mask for an LLM selector.
- For family or travel footage with wind noise, an absolute dB threshold is more predictable than a percentage. Check `--stats` first.
- Motion mode is a cheap complement to audio for silent B-roll. Pair it with blur and shake scores to drop junk.

## Limitations
- Loudness isn't meaning. It will keep a loud, boring crowd and cut a quiet, touching moment. Use transcripts or VLM scoring for semantic selection.
- Options have been renamed over versions (`--silent-speed` became `--when-silent speed:N`). Check `auto-editor --help` for your version.
