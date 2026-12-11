# DaVinci Resolve Studio: AI IntelliSearch, Face Detection and Smart Bins

- **Publisher:** Blackmagic Design (Neural Engine); reviewed by Digital Production (Uli Plank), DaVinci Resolve Club, DownloadSource, 4K Shooters, Newsshooter
- **Sources:**
  - Digital Production, "How much Intelligence in DaVinci Resolve's AI?" (Jul 2026): https://digitalproduction.com/2026/07/29/how-much-intelligence-in-davinci-resolves-ai/ (fetched)
  - DaVinci Resolve Club, "DaVinci Resolve 21 AI Tools: Free vs Studio": https://davinciresolveclub.com/davinci-resolve-21-ai-tools/ (fetched)
  - DownloadSource, "How to Use AI IntelliSearch in DaVinci Resolve": https://www.downloadsource.net/how-to-use-ai-intellisearch-in-davinci-resolve/n/25568/ (fetched)
  - Newsshooter, "DaVinci Resolve 21 final release" (Jun 2026): https://www.newsshooter.com/2026/06/02/davinci-resolve-21-final-release/ (fetched)
  - 4K Shooters, "How to Quickly Find People in Footage in Resolve 18": https://www.4kshooters.net/2022/09/25/how-to-quickly-find-people-in-footage-in-resolve-18/ (confirmed by search)
  - Blackmagic Forum thread on people keywords: https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=195098 (confirmed by search)
- **Type:** Official feature plus an independent hands-on review and tutorials
- **Cost:** Studio only, a one-time US$295 licence. The IntelliSearch model packs are separate downloads.
- **Why it's well regarded:** The Digital Production reviewer called IntelliSearch possibly "the most important" of Resolve 21's new AI functions. Face recognition held up in poor light, soft focus and motion blur. Everything runs locally.

## Two generations of the feature
### 1. Analyze Clips for People (Resolve 16 to 20, still present)
1. Select clips, right-click and choose **Analyze Clips for People**.
2. A dialog groups faces as "Person 1, Person 2…". Name each one.
3. Turn on **Preferences > User > Editing > Automatic smart bins for people metadata**. It is off by default, and forum users who skip it find their names never appear as bins. Shot and scene metadata smart bins live in the same place.

### 2. AI IntelliSearch (Resolve 21, released June 2026)
**Setup**
1. **Extras Download Manager:** install the **Faster** pack (about 1 GB) and/or the **Better** pack (over 4 GB). Resolve cannot be used while models download. All AI models together take nearly 15 GB, and you can delete the ones you don't use.
2. **Media Pool three-dot menu > IntelliSearch Mode:** choose Faster or Better.
3. Right-click a bin and choose **AI Tools > Analyze for Search** (AI Clip Analysis). The scope defaults to *all clips*, so switch to selected clips if you only want some. Tick **Identify faces during analysis** if you want people search. Faces are a second pass.

**Search**
- Open the Media Pool search and choose a mode: **Visual Only** (objects, people, colours, scenery), **Transcript Only** (needs transcription first), **Metadata** (filenames, timecode, keywords; no analysis needed), or **Search All**.
- **Search In** limits results to particular bins.
- **Full Clips** shows whole clips with yellow markers where matches occur. **Segments** shows only the matching portions, and dragging a segment to the timeline adds just that range.
- **Face Gallery:** click a face to see every clip or segment it appears in. Use **Manage Faces** to name people and fix wrong groupings.
- **Add as SmartBin:** saves the search as a dynamic bin that fills automatically as new footage is analysed.
- Related Resolve 21 tools: **SlateFinder/SlateID** (reads slates into metadata), Photo page support, and a scripting API for analysis.

## Hands-on findings (Digital Production, Mac mini M4 Pro, 24 GB)
- 580 HD clips, 1.5 hours, faces only: Faster took about 7 minutes. Better took about 1 hour 10 minutes and came close to the RAM ceiling.
- The GPU is pegged while the CPU sits idle. On mixed UHD footage, Better swapped memory.
- **Worked well:** faces (even in Faster mode), well-defined objects (phones, cars, motorbikes, shoes), scenery (mountains, forest), clothing colour, and cats, including in and out of frame. Adding a colour to a query narrows results.
- **Weak points:** English queries only (German and French failed). More false positives than misses. Cannot tell a shirt from a jacket. Controls are scattered across the interface. A cancelled analysis can leave clips falsely marked as analysed, so you must reset them.

## Tips
- Test Faster on a sample bin before committing hours to Better.
- With limited RAM: restart, run only Resolve, and analyse in batches.
- For UHD and larger footage, analyse HD proxies and relink later. Note that AI tools may use proxies unless "Always use full resolution media for AI Tools" is enabled, so know which you want.
- Open the full clip rather than trusting thumbnails.
- Hardware: the 21.1 notes cite 16 GB VRAM (Windows/Linux) or 16 GB unified memory (Apple Silicon) as a minimum. The reviewer recommends 48 to 64 GB on a Mac.

## Applying it to travel, family and wedding footage
- **Travel:** run Faster on the whole trip overnight. Build smart bins for "beach", "mountain", "food", "car/train" and each companion's face. New days of footage then sort themselves.
- **Family:** the face gallery is the killer feature for years of home video. Name each child once and get a smart bin per child that updates as you add footage.
- **Weddings:** name the couple, parents and wedding party. Smart bins per person make it easy to make sure every key relative appears in the film, which clients notice. Transcript search finds vow lines. With multicam ceremonies, SlateID is unlikely to apply, but face bins speed up angle selection.
