# Casey Faris: Matching Shots in DaVinci Resolve

- **Author / publisher:** Casey Faris (Ground Control / CreativeLive instructor; YouTube educator). Free YouTube tutorial "Tips for Matching Shots" written up by 4K Shooters; also Lesson 15 "Matching Shots" of his CreativeLive course *Color Correction in DaVinci Resolve*.
- **Sources:**
  - https://www.4kshooters.net/2016/03/17/more-tips-on-matching-shots-in-davinci-resolve-12/
  - https://www.creativelive.com/class/color-correction-in-davinci-resolve-casey-faris/lessons/matching-shots (course page, confirmed via search)
  - https://cinescopophilia.com/tips-matching-shots-davinci-resolve-colour-correction-tutorial-casey-faris/
- **Type:** Video tutorial + paid course
- **Why it's well regarded:** Faris is one of the most popular Resolve teachers on YouTube - clear, beginner-friendly, workflow-first; often recommended in Resolve communities alongside Blackmagic's own training.

## Workflow (example: clips from two Blackmagic cameras in BMD Film log)
1. **Normalise with a conversion LUT/transform** (BMD Film -> Rec.709) so differences between shots become visible (in his example two clips look cooler than the third).
2. **Grade one hero clip first** - balance shadows/mids/highlights, contrast and saturation. This sets the tone for the scene.
3. **Grab a still** of the graded hero (Gallery).
4. On the next clip, right-click viewer -> **Show Reference Wipe** (split screen with the still).
5. **Match by eye and with the waveform** in split-screen; close the visible gaps.
6. **Group similar clips** and copy the first clip's grade to save time.

## Tips
- Split-screen is "different than looking at those back and forth" - keep adjusting until they match side by side.
- If you're lost, **turn the grade off and start again**.
- Matching is a core professional colourist skill.

## Related Resolve tools (from search results)
- **Shot Match:** select the target clip, right-click the reference thumbnail -> *Shot Match to This Clip*. It's a starting point you either like or don't (it doesn't modify your manual settings) - per Larry Jordan.
- **ColorTrace** copies grades between projects/timelines (covered in a separate Faris tutorial).

## Takeaways for personal/travel/event video
- Mixed cameras (phone + drone + mirrorless + GoPro) are the norm in personal projects: convert each to Rec.709 properly, grade one hero per scene, then match the rest to it using split-screen and parade/waveform.
- Match within a scene first; let different scenes (beach vs night market) look different, but consistent within themselves.
