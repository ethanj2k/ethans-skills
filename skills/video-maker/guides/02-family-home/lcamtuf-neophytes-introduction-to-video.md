# A Neophyte's Introduction to Video

- **Author / publisher:** lcamtuf (Michal Zalewski), "lcamtuf's thing" Substack (now blog.coredump.cx)
- **Source URL:** https://blog.coredump.cx/p/a-neophytes-introduction-to-video (originally https://lcamtuf.substack.com/p/a-neophytes-introduction-to-video)
- **Date:** 6 December 2022
- **Type:** Long-form blog essay (shooting + editing + export for hobbyist family/DIY video)

## Why it is well regarded
Written by a well-known security engineer and meticulous hobbyist, it is one of the few end-to-end guides aimed squarely at a parent with a prosumer camera and no crew. It covers the whole pipeline down to export codec and quality numbers, and deliberately avoids "fix it in post" effects in favour of fundamentals. Widely shared on Hacker News.

## Techniques and tips

### Shooting with the edit in mind
- **Take length depends on genre.** For relaxed family footage (hikes, beach days) let takes run roughly 20-40 s and walk with the action. For tripod-based tutorial-style footage keep takes short (10-20 s), one action per take, and reposition the camera between takes so the result is not static.
- **Lens.** Handheld family footage: go wide (~24 mm full-frame equivalent). Longer lenses magnify shake and make it harder to keep kids/pets in frame. Use ~50 mm only for controlled, tight framing.
- **Lock exposure.** Use manual exposure or AE-lock outdoors; auto exposure "breathes" when you pan, which looks amateur and is hard to fix.
- **Log profile.** Shooting log (e.g. Canon Log 3) keeps highlight/shadow detail for grading, at the cost of footage that looks flat until corrected.
- **Resolution/frame rate.** He uses UHD 4K at ~24 fps for a cinematic feel; ~30 fps reads as "TV"; 50/60 fps is smooth but heavy. The single most important rule: **keep frame rate and resolution consistent across the whole project** - mixing them causes pain.
- **Shutter.** Matters little for static shots; for pans and fast motion keep it at or slower than ~2x frame rate (1/48 s at 24 fps) to avoid stutter; faster shutters help freeze splashes or aid stabilisation.
- **Audio.** On-camera stereo shotgun mic with a furry windscreen; mic set to +20 dB and **camera auto-gain off** (raising the mic's output and lowering the camera's preamp gives cleaner sound).

### Pre-edit organisation ("storyboarding" via filenames)
1. Copy everything off the cards; delete obvious rejects first.
2. Rename keepers with numeric prefixes and descriptions so the folder *is* the storyboard (e.g. `010 - hike - dogs running.mp4`, `020 - ...`). Leave gaps in numbering to insert clips later.
3. **Group by theme, not strict chronology.** A camping trip became three chapters (trail, camp by day, campfire at night) - this reduces disorienting back-and-forth.

### Music and narration
- Music is optional but powerful: sets mood, masks audio edits, and makes beat-synced cuts feel intentional.
- Avoid pop songs; pick ambient/cinematic tracks matched to the scenery (orchestral for big vistas, ethereal for misty lakes). He uses a royalty-free subscription library (Soundstripe).
- Record any voiceover before editing picture; he has used TTS for narration.

### Editing
- Software: DaVinci Resolve (free tier is enough). Budget time for tutorials.
- Basic loop: import, trim awkward heads/tails, arrange on the timeline, music on its own track.
- **Transitions:** hard cuts are fine when space/time continuity holds; watch for continuity errors (subject flips direction, background jumps). Avoid flashy wipes - they distract and date badly. Prefer cut-to-black then fade-in, or fade-to-black then hard start. A longer hold on black separates chapters.
- **Cut on the beat** so cuts feel like an "a-ha" rather than a jolt.
- **Audio mixing priorities:** first smooth abrupt changes in volume and background noise between adjacent clips. Use crossfades plus **J-cuts** (next clip's audio leads) and **L-cuts** (previous clip's audio trails) to hide bad audio at clip edges and bind shots together.
- **Colour:** for log footage apply the camera's conversion LUT first, then correct each clip like a photo (exposure, white balance, shadows/highlights). Watch the whole film start-to-finish to catch white-balance drift between locations/times of day. Stylised looks (e.g. warm orange "Wes Anderson") via colour balance, optional.

### Export, hosting and backup
- Render the master at the highest practical quality: H.265, 2560x1440, 4:2:2, constant quality ~CQ 2-5 (~20-40 Mbit/s). Make a separate web copy at CQ ~15-20 (2-3x smaller).
- Colour space Rec.709; gamma 2.2 commonly recommended, 2.4 may display better on YouTube.
- Keep at least two labelled backups, one offline.
- Hosting: YouTube for reach; Vimeo is better for private/embedded family videos (no ads, fewer moderation surprises).

### Deliberately omitted
Stabilisation, noise reduction, tracking, compositing - he argues beginners should get the fundamentals right in camera rather than lean on effects.
