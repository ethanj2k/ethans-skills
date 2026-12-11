# Ethan's skills

Agent skills for making home videos and kids' audio. They work in Claude Code
and other agents that load `SKILL.md` skills.

| Skill | What it does |
|---|---|
| [`footage-catalog`](skills/footage-catalog/SKILL.md) | Catalogs a folder or drive of raw footage: inventory, keyframe contact sheets, local transcripts with word timings, notes and ratings, and a searchable `review.html`. |
| [`video-maker`](skills/video-maker/SKILL.md) | Edits raw footage into a finished film: plan, music analysis, shot picking with subagents, jolt and motion checks, sound mix, subtitles, direct 4K render and delivery checks. Uses a `footage-catalog` catalog. Ships with about 200 editing guides in `guides/`. |
| [`youtube-audiobook`](skills/youtube-audiobook/SKILL.md) | Turns a YouTube read-along video into a narrated audiobook in your ElevenLabs voices, with cleaned-up text, delivery cues, sound effects and 4–5 minute parts. |
| [`tonie-upload`](skills/tonie-upload/SKILL.md) | Uploads an audio file or YouTube audio to a Creative Tonie (Toniebox) as new chapters. |

Each skill starts with its own **Requirements** section.

## Install

Copy or symlink a skill folder into your agent's skills directory, e.g. for
Claude Code:

```bash
git clone https://github.com/ethanj2k/ethans-skills.git
ln -s "$PWD/ethans-skills/skills/footage-catalog" ~/.claude/skills/footage-catalog
```

On Windows, copy the folder or use `mklink /D`.

## Layout

Each skill is a folder `skills/<name>/` with a `SKILL.md` and any scripts it
uses. Scripts are run from the skill folder by path; nothing is installed
globally.
