# Twelve Labs (video understanding API: Marengo search, Pegasus analysis)

- **Publisher:** Twelve Labs
- **Sources:** Twelve Labs homepage: https://www.twelvelabs.io/ (fetched)
- **Type:** Developer API and Playground (not an NLE plug-in)
- **Cost:** Free tier and Playground. Paid and enterprise pricing on their pricing page (not captured).
- **Why it's well regarded:** It is the leading dedicated video foundation-model platform, used by media companies (an NFL Media testimonial) to search large archives by content. Several tools in this space build on similar multimodal-embedding ideas.

## What it offers
- **Marengo** (multimodal embeddings): indexes video so you can search by what happens (actions, scenes, dialogue, emotions) instead of tags. The vendor claims indexing at about 60x real time.
- **Pegasus** (video language model): reasons over up to 2 hours of a video's timeline, tracking entities, cause and narrative, for summaries, chapters, highlights and Q&A.
- **Jockey:** an agent layer.
- Capabilities listed: Create Highlights, Segment Content, Generate Insights, Compliance. Access via API, SDK and MCP.

## How an editor would use it
It has no NLE panel. You need some scripting or a third-party app built on it:
1. Create an index and upload footage via the Playground or API.
2. Query it with natural language ("couple laughing on a beach at golden hour"), or ask Pegasus for a summary, chapters or the "top 10 highlight moments with timestamps".
3. Convert the returned timestamps into markers or an EDL/XML for your NLE. See `../diy-pipelines/` for scripting approaches.

## Limitations
- It is a developer tool. Uploading to the cloud means privacy and consent considerations for personal footage.
- Highlight picking is generic. It doesn't know which relative matters to you.

## Applying it to travel, family and wedding footage
- **Travel:** for a huge multi-trip archive, index everything and query in natural language across years. This is more powerful than per-project NLE search but needs scripting.
- **Family:** auto-chaptering of long, unedited home-video tapes after digitisation, such as "Christmas morning", "beach day", "school play".
- **Weddings:** generate a timestamped list of candidate highlight moments from 8+ hours of coverage as a starting point for culling. Get the couple's consent before uploading.
