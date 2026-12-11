# How to Achieve Perfect Slow-Motion Results in Post

- **Author / publisher:** Noam Kroll, PremiumBeat (2015)
- **Source:** https://www.premiumbeat.com/blog/how-to-achieve-perfect-slow-motion-results-in-post/
- **Type:** Article / technical reference
- **Why it's well regarded:** Gives the exact conform percentages every editor needs and explains the shutter logic behind clean slow motion.

## The rule
- **Shutter = 1 / (2 x frame rate)** (180-degree shutter). 24p -> 1/48 (1/50 in practice). Faster = staccato "fast-frame" look; slower = smeary blur.

## Conforming correctly
- Shoot 48 fps at 1/96 and play it at **50%** in a 24p timeline -> it behaves exactly like 24p at 1/48: perfect slow motion.
- Drop that same clip in at 100% and it looks like 24p with a 1/96 shutter -> choppy "fast-frame" look.
- **Formula: timeline fps / capture fps = slow-motion speed %.**

## Speed table (24p timeline)
| Capture fps | Speed |
|---|---|
| 30 | 80% |
| 48 | 50% |
| 60 | 40% |
| 96 | 25% |
| 100 | 24% |
| 120 | 20% |
| 180 | ~13.3% |
| 240 | 10% |
- For 25p timelines: 50 fps -> 50%, 100 -> 25%. For 30p: 60 -> 50%, 120 -> 25%.
- (Editor's note, not from the article: most NLEs can also do this automatically: "interpret footage"/"conform to timeline frame rate" in Premiere; Resolve's clip attributes; FCP "Automatic Speed".)

## Takeaways (editor's note)
- Slow motion at exact conform percentages looks clean; arbitrary percentages (e.g. 60 fps at 55%) cause duplicated/blended frames - use optical flow only when you must go slower than the capture allows.
