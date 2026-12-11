# AI-Assisted Video Editing: Commercial Tools and Apps

This folder covers commercial and app-based AI tools for cataloguing footage, transcribing it, detecting shaky or unusable shots, stabilising, deciding where to cut, reframing, audio cleanup and colour matching. Each guide is applied to **travel, family and wedding** footage. Research was done in October 2026. Each file lists its sources, and every one was either fetched directly or confirmed to exist by search; the files say which. Self-scripted approaches are in `../diy-pipelines/`.

## Index

### Adobe Premiere
- [premiere-pro-text-based-editing.md](premiere-pro-text-based-editing.md): Speech to Text, editing by transcript, and bulk filler and pause deletion (Extract vs Lift).
- [premiere-pro-enhance-speech.md](premiere-pro-enhance-speech.md): one-click AI dialogue cleanup, the Mix Amount slider, and a blend trick for naturalness.
- [premiere-pro-auto-reframe.md](premiere-pro-auto-reframe.md): AI pan-and-scan to 9:16 or 1:1, motion presets, and nesting trade-offs (Larry Jordan).
- [premiere-pro-media-intelligence-search.md](premiere-pro-media-intelligence-search.md): on-device natural-language search of visuals, speech and metadata; the stock-project trick.
- [premiere-pro-generative-extend.md](premiere-pro-generative-extend.md): Firefly adds up to 2 seconds of video or 10 seconds of ambient audio; limits and test results.
- [premiere-pro-object-mask.md](premiere-pro-object-mask.md): Premiere 26 one-click tracked masks for secondary colour and blurring.

### DaVinci Resolve (Studio Neural Engine)
- [davinci-resolve-intellisearch-and-face-detection.md](davinci-resolve-intellisearch-and-face-detection.md): Resolve 21 IntelliSearch, the Face Gallery and auto Smart Bins, with hands-on benchmarks.
- [davinci-resolve-ai-editing-and-audio-tools.md](davinci-resolve-ai-editing-and-audio-tools.md): IntelliScript, IntelliCut, SmartSwitch, Audio Assistant, Dialogue Matcher, Music Editor, beat detection, Speed Warp, Motion Deblur.
- [davinci-resolve-stabilizer-and-smart-reframe.md](davinci-resolve-stabilizer-and-smart-reframe.md): Translation, Similarity and Perspective modes; Cropping Ratio, Smooth and Strength; Fusion fallback; Smart Reframe.
- [davinci-resolve-voice-isolation.md](davinci-resolve-voice-isolation.md): neural speech isolation, with a 70 to 85% sweet spot.

### Apple Final Cut Pro
- [final-cut-pro-analysis-and-stabilization.md](final-cut-pro-analysis-and-stabilization.md): Find People and shot-type keywords, Balance Color, the fate of "Excessive Shake", and InertiaCam vs SmoothCam.
- [final-cut-pro-12-search-and-beat-detection.md](final-cut-pro-12-search-and-beat-detection.md): Transcript Search, Visual Search and the beat grid (Iain Anderson's tests).
- [final-cut-pro-12-3-captions-automask-match-color-edit-detection.md](final-cut-pro-12-3-captions-automask-match-color-edit-detection.md): Generate Captions, Magnetic and Auto Mask, editable Match Color, Detect Edits.
- [final-cut-pro-ipad-montage-maker.md](final-cut-pro-ipad-montage-maker.md): automatic beat-synced highlight montage with Auto Crop on iPad.

### Third-party editors and assistants
- [descript.md](descript.md): edit-by-transcript, Remove Filler Words and Retakes, Studio Sound, and the Underlord agent.
- [capcut.md](capcut.md): free-to-start social editor with captions, long-to-shorts, reframe, stabilise and auto colour; privacy and paywall caveats.
- [eddie-ai.md](eddie-ai.md): AI assistant editor with excellent B-roll logging; rough cuts divide opinion.
- [selects-by-cutback.md](selects-by-cutback.md): pre-NLE sync, chapters and QC flags for blurry or shaky shots, with native project handoff.
- [jumper.md](jumper.md): offline natural-language search across all NLEs, plus faces and Find Similar; rated best search by Anderson.
- [gling.md](gling.md): YouTuber tool that removes bad takes, silences and fillers, then exports to an NLE.
- [autocut.md](autocut.md): Premiere and Resolve (including Free) plug-ins for silences, repeats, zooms, captions and podcast switching.
- [autopod.md](autopod.md): Premiere plug-ins for multicam podcast cutting, jump cuts and social clips.
- [simon-says.md](simon-says.md): 100-language transcription and translation with NLE extensions and an assembly tool.
- [opusclip.md](opusclip.md): long video to shorts with a virality score; expect to discard 20 to 40% of clips.
- [frame-io-transcription-and-search.md](frame-io-transcription-and-search.md): client-side transcript search, Speaker ID and editable captions.

### Enhancement and generative
- [topaz-video.md](topaz-video.md): AI stabilisation (auto-crop or full-frame outpainting), motion deblur, upscaling, frame interpolation.
- [runway-aleph.md](runway-aleph.md): prompt-based relighting, object removal and angle changes on 5 to 10 second clips.
- [twelve-labs.md](twelve-labs.md): video-understanding API (Marengo search, Pegasus summaries and highlights) for custom pipelines.

### Consumer auto-edits
- [google-photos-highlight-videos.md](google-photos-highlight-videos.md): one-prompt highlight reels, beat-synced templates, the Dec 2025 editor.
- [apple-photos-memory-movies.md](apple-photos-memory-movies.md): Apple Intelligence "describe a memory" movies, plus music and mix editing.

### Wedding-specific and synthesis
- [imagen-and-wedding-ai-tools.md](imagen-and-wedding-ai-tools.md): Imagen Video grading and culling, an AI wedding checklist, and an end-to-end wedding workflow.
- [masv-ai-video-editor-roundup.md](masv-ai-video-editor-roundup.md): Jonny Elwyn tests 10 tools, including Spingle (auto-cull of shaky, blurry and overexposed footage) and Quickture.
- [editor-consensus-and-skepticism.md](editor-consensus-and-skepticism.md): what r/editors and working editors say; AI for prep, humans for judgement.

## Capability matrix

Key: **Y** = built-in, strong; **~** = partial, limited or indirect; **-** = not offered. "Shake detection" means *flagging* shaky or unusable footage, as distinct from fixing it with stabilisation.

| Tool | Cataloguing / search | Transcription / text editing | Shake / unusable detection | Stabilisation | Cut decisions | Audio cleanup | Colour matching |
|---|---|---|---|---|---|---|---|
| Premiere Pro | Y (Media Intelligence) | Y (text-based, fillers and pauses) | - | Y (Warp Stabilizer, not AI-specific) | ~ (filler and pause delete, Auto Reframe, Remix) | Y (Enhance Speech) | ~ (Color Match) |
| DaVinci Resolve Studio | Y (IntelliSearch, faces, Smart Bins) | Y (transcription, IntelliScript) | ~ (SlateFinder only) | Y (Translation, Similarity, Perspective; Fusion) | Y (IntelliCut silences, SmartSwitch, beat markers, Music Editor) | Y (Voice Isolation, Dialogue Matcher, Audio Assistant) | Y (shot match, Magic Mask) |
| Final Cut Pro (Mac) | Y (Visual Search, Find People keywords) | ~ (Transcript Search, captions; no visible transcript) | ~ (legacy Excessive Shake tags) | Y (InertiaCam, SmoothCam, rolling shutter) | ~ (beat grid, Edit Detection) | ~ (Voice Isolation, Enhance Audio) | Y (Match Color, Balance Color) |
| FCP for iPad (Montage Maker) | ~ | ~ | - | - | Y (auto highlight montage to beat) | - | - |
| Descript | ~ | Y (best-in-class text editing) | - | - | Y (filler, retake removal, Underlord) | Y (Studio Sound) | - |
| CapCut | ~ | Y (captions, filler removal) | - | Y (AI stabilise) | Y (long-to-shorts) | Y (reduce noise) | ~ (Auto adjust) |
| Eddie AI | Y (B-roll logging) | Y | - | - | Y (rough cuts, multicam) | ~ | ~ (newer) |
| Selects (Cutback) | Y (chapters, scenes, search) | Y (speaker-labelled) | **Y (blurry, shaky, out-of-focus flags)** | - | Y (silences, speaker switching, drafts) | - | - |
| Spingle AI (beta) | ~ (search) | - | **Y (auto-cull shaky, overexposed, out-of-focus)** | - | ~ (selects to Track 2) | - | - |
| Jumper | Y (visual, speech, faces, Find Similar) | ~ (Script Editor) | - | - | ~ (agentic selects via MCP) | - | - |
| Gling | - | Y | - | - | Y (bad takes, silences, fillers) | ~ (noise removal) | - |
| AutoCut | - | ~ (captions) | - | - | Y (silences, repeats, podcast angles) | - | - |
| Autopod | - | - | - | - | Y (multicam, jump cuts) | - | - |
| Simon Says | ~ (transcript search) | Y (100 languages, assemble) | - | - | ~ (assembly) | - | - |
| OpusClip | - | Y (captions) | - | - | Y (highlight clips, virality rank) | - | - |
| Twelve Labs | Y (API search) | ~ | ~ (via custom prompts) | - | ~ (highlights API) | - | - |
| Runway | - | - | - | - | - | - | ~ (relight) |
| Topaz Video | - | - | - | **Y (full-frame outpaint, deblur)** | - | - | - |
| Google Photos | Y (people, places) | - | ~ (skips weak shots implicitly) | ~ | Y (auto highlight, beat sync) | - | - |
| Apple Photos Memories | Y (people, places) | - | ~ | - | Y (narrative auto-movie) | - | ~ (looks) |
| Imagen Video | - | - | - | - | ~ (culling, sequencing per vendor) | - | Y (style grading, exposure balance) |
| Frame.io | ~ | Y (27 languages, search) | - | - | - | - | - |

## Recommended AI-assisted workflow for a travel video

Assumptions: a 1 to 3 week trip, mixed sources (mirrorless camera, phone, action cam, drone), a few pieces to camera, and a 5 to 10 minute music-led film plus a 9:16 Reel. Adapt the tool choice to your NLE. One option per NLE is given at each step.

1. **Ingest and back up.** Copy cards to a dated folder structure (`/Trip/Day03_Kyoto/CameraA`). AI never touches originals.
2. **Cull the unusable first (QC pass).**
   - Run Selects or Spingle to flag **shaky, blurry, out-of-focus and overexposed** clips plus "dead" footage (pocket recordings, waiting). Move flagged clips to a `_Rejects` bin, but don't delete them.
   - With no budget: sort clips by duration (very short clips are often accidental), or use a DIY sharpness and motion script (see `../diy-pipelines/`).
3. **Catalogue and index.**
   - Resolve: IntelliSearch (Faster model) with **Identify faces**. Name travel companions, then save Smart Bins ("beach", "food", "temple", "train", one per person).
   - Premiere: let Media Intelligence index, and build stringouts from Search queries.
   - FCP: Find People plus Visual Search, saved as Smart Collections.
   - Archive-scale or cross-NLE: Jumper (offline), including **Find Similar** to gather alternatives for a hero shot.
   - Optionally, Eddie for rich text descriptions of B-roll if cloud upload is acceptable.
4. **Transcribe the talking bits.** Transcribe pieces to camera and any interviews with locals (Simon Says for languages your NLE lacks). Fix place-name spellings. Use Gling or Descript Remove Retakes if you did several takes of each line, then keep the best take. Tighten fillers lightly in Premiere's text-based editor, but keep natural pauses.
5. **Build the structure yourself.** Decide the story: chronological, thematic, or a single journey arc. Optional sanity check: generate a Google Photos highlight or an Apple Memory movie of the trip to see which moments an algorithm thinks are highlights, then ignore or borrow from it.
6. **Music and beat-synced cutting.** Pick the track. Run Resolve **Detect Music Beats**, FCP **Beat Detection** (Option-B, 0 for the grid), or Premiere's beat markers or Remix. Lay hero shots on section changes and downbeats and B-roll on bars. Vary the rhythm. Fit the song to length with Resolve Music Editor or Premiere Remix. FCP for iPad Montage Maker can produce a quick beat-synced first draft from favourited clips.
7. **Fix shake that's worth saving.**
   - First, NLE stabilisers on the trimmed range: Resolve Translation or Similarity at moderate Smooth; FCP InertiaCam (Tripod Mode for handheld "static" shots); Premiere Warp Stabilizer. Keep some motion so it still feels handheld.
   - Severe shake or motion blur on a must-have shot: **Topaz Video** (auto-crop at 50 to 70% plus Themis Motion Deblur), or full-frame if you can't lose the edges.
   - Phone jello: rolling-shutter correction (FCP or Topaz) or Resolve Similarity.
8. **Fill gaps and fix flaws (sparingly).** Premiere Generative Extend to hold a landscape shot to the beat (static shots only). Runway or Object Mask to remove or blur a stray tourist or licence plate. Topaz or SuperScale to upscale action-cam or drone clips to match the main camera.
9. **Audio cleanup.** Dialogue: Resolve Voice Isolation (70 to 85%), Premiere Enhance Speech (moderate Mix plus blend), or Descript Studio Sound. Keep a separate ambience track so places still sound like places. Resolve Dialogue Matcher evens out phone and camera mic differences, and Audio Assistant gives a quick balanced first mix.
10. **Colour matching.** Normalise logs and LUTs, then auto-match cameras: Resolve shot match, FCP 12.3 **Match Color** (editable, plus Super Highlights for skies), Premiere Color Match, or CapCut Auto adjust for phone-only edits. Use AI masks for local fixes: FCP Auto Mask "sky", Resolve Magic Mask, Premiere Object Mask. Finish the creative look by hand.
11. **Captions and social versions.** Generate captions (Premiere, Resolve, FCP 12.3 Generate Captions, CapCut). Make the 9:16 Reel with Premiere **Auto Reframe** (Faster Motion for walking and drone shots), Resolve Smart Reframe, FCP Smart Conform or Auto Crop, or CapCut. Check every shot for a subject cut in half. Optionally run OpusClip on long vlog footage for extra short clips.
12. **Human final pass.** Watch the full film with fresh eyes. Check that every companion appears, that pacing breathes, that no AI artefacts remain (faces, edges, flicker), and that AI-generated frames are disclosed if anyone would care.

**Privacy note:** for personal or family footage, prefer on-device tools (Resolve Studio, Premiere Media Intelligence, FCP, Jumper, Topaz local). Cloud tools (Eddie, Spingle, Runway, CapCut, Twelve Labs, OpusClip, Frame.io) need an upload and, for weddings, client consent. Check how Selects processes media before using it on client footage, because its privacy model was not stated on the pages reviewed.
