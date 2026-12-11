# TikTok Newsroom: How TikTok Recommends Videos #ForYou

- **Author / publisher:** TikTok (official Newsroom)
- **Date:** 18 June 2020. This is old, but it is still TikTok's main public explanation of the For You feed. Related posts: "Learn why a video is recommended For You" (c. 2022) and the Transparency Center page "Introduction to the TikTok recommendation system" (undated).
- **Source URLs:**
  - https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you (fetched)
  - https://newsroom.tiktok.com/en-us/learn-why-a-video-is-recommended-for-you (confirmed via search only)
  - https://www.tiktok.com/transparency/en/recommendation-system (page would not render when fetched; summary below comes from search snippets)
- **Type:** Official docs / company blog post

## Why it's included
This is TikTok's own description of what the feed ranks on. Every third-party guide in this folder builds on it. The core mechanics have not been publicly contradicted since. However, the US feed was retrained on US-only data in 2026 (see `algo-socialpilot-2026-changes-us-retrain.md`), so read this as the principles, not a current spec.

## Techniques
### 1. What the feed ranks on (official)
- **User interactions** carry the most weight: likes, shares, follows, comments, the content a viewer makes, "Not interested" taps and hidden creators or sounds.
- **Video information** carries medium weight: captions, sounds and hashtags. Later guides add on-screen text and speech (see the Hootsuite and Sprout files).
- **Device and account settings** carry low weight: language, country and device type.
- **Finishing a video is a strong signal.** TikTok's own example: a viewer who watches a longer video from start to finish gives a stronger signal than a viewer who simply shares a country with the creator.
- **Editor action:** treat completion and watch time as the target. Every second you cut that doesn't earn its place raises the share of viewers who reach the end.

### 2. Followers are not a direct factor
- TikTok says neither follower count nor past hit videos are direct ranking factors. Big accounts get more views only indirectly.
- **Editor action:** a family travel account with few followers can still reach the For You feed. Each video stands on its own hook and retention.

### 3. Diversity rules affect sound and series choices
- The feed generally won't show two videos in a row from the **same creator** or with the **same sound**.
- It excludes duplicates, already-seen videos and spam. Just-uploaded videos and videos still under review may not be eligible yet.
- TikTok deliberately mixes in videos outside a viewer's stated interests to avoid filter bubbles. That is how a new account's video reaches strangers.
- **Editor action:** don't re-upload the same cut with a trivial change, because duplicates are filtered. Make each post genuinely different (new hook, new angle).

### 4. The five-step pipeline (Transparency Center, via search snippet)
- The feed is built in five steps: **select candidates, predict, rank, check similarity, apply recommendation rules**.
- The models predict the chance a viewer will **like, share, comment on or skip** a video, then combine those predictions into one score.
- **Editor action:** "skip" is an explicitly predicted outcome. The opening second exists to stop the skip.

### 5. "Why this video" (c. 2022)
- Viewers can tap "Why this video" in the share panel. Reasons shown include content watched, liked or shared, searches, accounts followed and content posted recently in the viewer's region.
- Note that **searches** and **region** both appear as reasons. This supports using keywords and location (see the search files).
