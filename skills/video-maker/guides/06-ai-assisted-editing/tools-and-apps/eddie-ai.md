# Eddie AI (AI Assistant Editor: logging, rough cuts, multicam)

- **Publisher:** Eddie AI; reviewed by No Film School, MASV, Wonder Tools, Wondershare/Filmora (quoting Reddit), and critiqued by Jeff Cvitkovic (Heroscope Media)
- **Sources:**
  - Eddie AI homepage: https://www.heyeddie.ai/ (fetched)
  - No Film School, "Reviewing Eddie — Your Secret AI-Powered Assistant Video Editor?": https://nofilmschool.com/ai-assistant-video-editor (fetched)
  - No Film School, "How to Let AI Log and Organize Footage For You": https://nofilmschool.com/let-ai-log-organize-footage (confirmed by search)
  - No Film School, "Speed Up Your AI-Assisted Edits With New Feedback and Unified Logging Modes": https://nofilmschool.com/eddie-ai-upgrades (confirmed by search)
  - MASV roundup (Mar 2026): https://masv.io/blog/best-ai-video-editor (fetched)
  - Filmora, "Eddie AI Review" (quotes r/editors and r/filmmaking): https://filmora.wondershare.com/video-editor-review/eddie-ai-review.html (fetched; written by a competitor)
  - Heroscope Media, "Why AI editing isn't editing": https://heroscopemedia.substack.com/p/why-ai-editing-isnt-editing (fetched)
  - Wonder Tools, "Meet Eddie": https://wondertools.substack.com/p/eddie-ai-video-editing (confirmed by search)
- **Type:** Standalone app (web, Mac, Windows, iPhone) that exports to NLEs
- **Cost:** Pricing has changed. The homepage (fetched Oct 2026) shows **pay-as-you-go credits**: 1,000 free on signup, then $10 per 1,000 credits (about 1 hour of footage) up to $350 per 50,000, with no expiry. Earlier 2026 reviews (MASV, Filmora) quote subscription tiers: Pro $199/month for 10 exports, Pro+ $399, Ultra $1,499, and $15 per export on Flex. Check before buying.
- **Why it's well regarded:** Reddit and reviewers single out its **B-roll logging** as the standout: detailed visual descriptions, shot types, grouping and stringouts. XML round-trips relink cleanly to Premiere, Resolve and FCP.

## What it does
- **A-roll:** transcribes, finds strong soundbites, strips fillers, false starts and silences.
- **B-roll logging:** describes each clip, groups related clips, and creates stringouts per topic. No Film School: the short description is prepended to the clip name in the NLE, and the long description goes into Premiere's Description column, so it is searchable in your NLE.
- **Rough cuts by chat:** "Hey Eddie, create a 3-minute cut about X with a strong hook." It builds staged story structures. MASV saw four-part arcs.
- **Multicam:** syncs by audio and visual cues and switches to the active speaker (up to 6 angles on Pro).
- **Script-based editing:** matches footage to a script or VO and picks the best takes.
- **Cut feedback:** upload a cut of up to 40 minutes for timestamped notes.
- **"Night Shift":** overnight processing so clips are sorted and a rough cut is waiting in the morning.
- Newer extras: colour, music with ducking, captions, social clips, an MCP/API/CLI.

## Workflow (No Film School hands-on)
1. Upload footage and let Eddie ingest it. MASV saw 3 hours of interviews in about 15 minutes on an M4 Max.
2. Ask for structure: "list the key topics", then "find the bites about X".
3. Ask for a cut: "make a coherent 3-minute edit from these bites".
4. Refine with subjective notes: "add a stronger hook". Ask for alternative storylines and compare. Ask it to explain its choices.
5. Export XML to Resolve, Premiere or FCP (it relinked even with non-zero start timecode) and finish there.

## Criticism and limits
- **Prompting overhead:** an r/filmmaking user spent "more time writing prompt after prompt just to get a 'so-so' cut". The No Film School reviewer also struggled until they wrote conversational, intention-based prompts.
- **Taste:** Cvitkovic tested a 52-minute interview with more than ten prompts. Eddie found where topics were discussed but not the *best* bites. It missed delivery, humour and emotion: "picked the what but missed the why". He also argues multicam switching solves a problem editors don't have.
- An r/editors free-tier user said 5 clips were "thrown into folders with annoying names".
- AI cuts can feel choppy and lack emotional timing. It is weak on music videos, narrative and short-form.
- It is a cloud service, so uploads matter for big shoots and NDAs (the vendor claims SOC 2 and no training on your media).

## Applying it to travel, family and wedding footage
- **Travel:** use it mainly as a **B-roll logger**. Upload the trip's B-roll and get descriptive clip names and topic stringouts ("markets", "transport", "food", "beaches") in your NLE. Don't expect it to build a music-led travel montage.
- **Family:** good for long recorded interviews (oral history). Ask for "stories about the farm" or "funny moments" stringouts.
- **Weddings:** upload speeches and vows and ask for "the most emotional lines" stringout, then judge them yourself. Multicam sync can save time on 3 to 6 camera ceremonies. Check the client contract or privacy expectations before uploading to the cloud.
