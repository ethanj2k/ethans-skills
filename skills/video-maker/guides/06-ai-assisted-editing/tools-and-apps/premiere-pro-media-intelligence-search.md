# Premiere Pro: Media Intelligence and the Search Panel (AI footage search)

- **Publisher:** Adobe; reviewed by Larry Jordan and ProVideo Coalition (Jeff Greenberg); covered in Adobe's newsroom
- **Sources:**
  - Larry Jordan, "AI-Powered Media Intelligence Search in Premiere Pro 2025": https://larryjordan.com/articles/ai-powered-media-intelligence-search-in-premiere-pro-2025/ (fetched)
  - ProVideo Coalition, "Tool Tip Tuesday: Use Visual Search to find Hidden Assets" (Jeff Greenberg, May 2025): https://www.provideocoalition.com/tool-tip-tuesday-for-adobe-premiere-pro-use-visual-search-to-find-hidden-assets/ (fetched; Adobe-sponsored series)
  - Adobe newsroom, April 2025 release: https://news.adobe.com/news/2025/04/new-ai-innovation-in-industry (fetched)
  - Adobe Help, "Search media using AI in Premiere": https://helpx.adobe.com/premiere/desktop/organize-media/file-organization/search-for-media-using-ai-powered-media-intelligence.html (confirmed by search)
  - Larry Jordan, "New! Media Intelligence-Assisted Search in Adobe Premiere 25.6": https://larryjordan.com/articles/new-media-intelligence-assisted-search-in-adobe-premiere-25-6/ (confirmed by search)
- **Type:** Official feature plus independent reviews
- **Cost:** Included with Premiere (25.2 and later). Analysis runs on-device, and Adobe says your media is not used for training.
- **Why it's well regarded:** It is the first built-in natural-language footage search in a major NLE. It works offline, is faster than real time, and needs no manual tagging.

## What it does
When you import media, Premiere analyses it in the background with on-device models and stores the results in the media cache. You can then search in plain English across:
- **Visuals:** people, objects, locations, camera angles, lighting
- **Spoken words:** clips are auto-transcribed in the background
- **Metadata:** shoot date, location, camera type

It works on stills as well as video.

## Workflow
1. Turn it on under **Settings > Media Intelligence** if it isn't already on. Newly imported clips are then analysed automatically.
2. Import media. Progress shows in the **Progress** panel (icon at the top right).
3. Open the **Search** panel with the small magnifier icon at the top right, or **Window > Search**. Larry Jordan notes how easy this icon is to miss.
4. You can search before indexing finishes.
5. Type a descriptive query. Larry's example "snow and sun" found clips that were not named anything like that.
6. Narrow results with **Filter**, which has more than two dozen stackable criteria.

## Tips (Greenberg and Larry Jordan)
- Multi-word, descriptive queries beat single words. Include lighting, angle and setting ("wide shot of beach at sunset").
- If a search misses, rephrase as though describing the shot to someone who has never seen it.
- Set the scope drop-down to **Visuals** rather than "Everything" so dialogue matches don't swamp results.
- Restrict to **Source** to exclude matches inside sequences, or search **Sequences** only if you keep topic stringouts.
- Close projects you don't need, because search covers every open project.
- **Stock-library trick:** build a dedicated "Stock/Archive" project, import all your old travel B-roll, and let it index. You can then search your back catalogue.

## Limitations
- It analyses a reduced-resolution version as a sequence of stills, so it misses small details and fast motion (Larry Jordan).
- It only searches media imported into open projects. For whole-drive search, use Jumper or a DAM.
- Labels are sometimes wrong. Greenberg's view is that imperfect cataloguing still beats none.
- At the time of review it could not combine metadata and visual criteria in one query.
- English queries only.
- **Shared storage:** the storage vendor ELEMENTS reported heavy network traffic during analysis. Turn it off in Settings if you edit from a NAS.

## Applying it to travel, family and wedding footage
- **Travel:** dump a whole trip into one project and let it index. Then search "street food stall at night", "aerial coastline", "train window", "temple interior" to build themed stringouts quickly.
- **Family:** search "birthday cake candles", "child on swing", "dog running on grass". Analysis also works on phone stills, so mixed photo and video archives become searchable.
- **Weddings:** search "rings close-up", "bride getting ready", "dancing crowd", "speech at microphone". Combine with transcript search for key spoken lines ("I do", names).
