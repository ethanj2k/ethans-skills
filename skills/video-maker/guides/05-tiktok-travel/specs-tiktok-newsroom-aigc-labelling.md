# Helping People Spot and Understand AI-Generated Content on TikTok (and earlier AIGC posts)

- **Author / publisher:** TikTok Newsroom
- **Date:** 10 July 2026 (latest); earlier posts 9 May 2024 ("Partnering with our industry to advance AI transparency and literacy", fetched) and ~18 November 2025 ("More ways to spot, shape and understand AI-generated content", confirmed via search)
- **Source URL:** https://newsroom.tiktok.com/helping-people-spot-and-understand-ai-generated-content-on-tiktok?lang=en-GB ; https://newsroom.tiktok.com/en-us/partnering-with-our-industry-to-advance-ai-transparency-and-literacy ; https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-content?lang=en
- **Type:** Official announcements (the 2026 post was confirmed via search snippets and press coverage, e.g. Tech Times 13 July 2026; the May 2024 post was fetched directly). The Help Centre AIGC page redirects to a JS page that could not be read.

## Why it's included
AI tools are now part of the editing pipeline (upscaling, object removal, generated skies, AI voice). TikTok labels AI content automatically from file metadata, so the editor must know what triggers a label and when a manual label is mandatory.

## Techniques
### 1. What must be labelled
- Creators must disclose **realistic** AI-generated or significantly AI-edited content (people or scenes that look real). Required since 2023.
- Misleading AIGC is prohibited whether labelled or not.
- Turn on the **AI-generated content** setting in the post's More options / settings before posting.
- Routine AI-assisted edits (denoise, auto-captions, colour) are not described as needing a label; generated or replaced realistic scenery or people is. Use judgement: a generated sunset sky on real footage is "significantly edited".

### 2. Automatic labelling
- TikTok auto-labels content made with **TikTok's own AI effects** and content carrying **C2PA Content Credentials** (since May 2024; images and video, audio later).
- From November 2025 TikTok also adds an **invisible watermark** to content made with its AI tools (e.g. AI Editor Pro) and C2PA-tagged uploads.
- Auto labels from metadata reportedly can't be removed by the creator once applied (third-party reports).
- July 2026: TikTok has labelled **over 3 billion** videos as AIGC (up from 1.3 billion in November 2025); joined the C2PA Steering Committee. EU AI Act Article 50 transparency rules apply from 2 August 2026.

### 3. Editing implications
- Adobe Firefly / generative fill, some AI video generators and some phone AI-edit tools embed C2PA. If those frames end up in the master, label the post yourself. An FFmpeg re-encode may or may not carry the metadata through; never strip metadata to avoid a label (auto-detection also uses watermarks and AI models).
- Viewers can turn AIGC down in their feed (Settings > Content preferences > Manage topics), so heavily AI-looking travel shots may reach fewer people.
