# Premiere Pro: Auto Reframe

- **Publisher:** Adobe; reviewed by Larry Jordan
- **Sources:**
  - Larry Jordan, "First Look: Auto-Reframe in Adobe Premiere Pro": https://larryjordan.com/articles/first-look-auto-reframe-in-adobe-premiere-cc-2020/ (fetched)
  - Adobe Help, "Add Auto Reframe effect to sequences in Premiere": https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-sequence.html (exists, confirmed by search)
- **Type:** Official docs plus an independent first-look review
- **Cost:** Included with Premiere
- **Why it's well regarded:** It converts a finished 16:9 edit into 9:16, 1:1 or 4:5 versions in one pass. AI pan-and-scan keeps the subject in frame, and the result is plain keyframes you can override.

## Two ways to use it
### Per clip (effect)
1. Put the clip in a sequence with a different aspect ratio, for example horizontal footage in a 9:16 sequence.
2. Apply **Effects > Video Effects > Transform > Auto Reframe**, or find it in Effect Controls.
3. Choose a **Motion Tracking** preset:
   - **Slower Motion:** little or no camera movement, such as talking heads. Gives near-static framing with few keyframes.
   - **Default:** suits most content, but fast action may be lost.
   - **Faster Motion:** sports, skateboarding, running kids. It follows aggressively and adds many keyframes.
4. Click **Analyze**. Premiere pans and scans to follow the action.

### Whole sequence
1. Right-click the sequence in the Project panel and choose **Auto Reframe Sequence**, or use the Sequence menu.
2. Choose a target aspect ratio (preset or custom).
3. Choose a nesting option:
   - **Nest clips** keeps your existing Motion keyframes and speed changes, but soft transitions break because nested clips have no handles.
   - **Don't nest** keeps transitions but replaces existing Motion settings.
4. Click **Create**. Premiere builds a duplicate sequence in an "Auto Reframed Sequences" bin and leaves the original untouched.

## Fixing results
- If the framing looks jittery, switch to **Slower Motion**.
- If it follows the background instead of the subject, try **Faster Motion**.
- If tracking is bad across a long stretch, delete the Auto Reframe keyframes and set three to five manual keyframes at key moments. That is quicker than fixing dozens.
- Larry Jordan points out that everything is non-destructive and can be overridden in **Effect Controls > Motion**.

## Limitations (Larry Jordan)
- It is just cropping. Wide to tall works. Tall to wide loses quality badly because there are not enough pixels.
- Titles and lower thirds built for 16:9 usually need redesigning for 1:1 or 9:16.
- The option sometimes fails to appear on timeline clips. Trashing preferences may help.
- Plan your aspect ratios before shooting. Framing a little loose, or shooting 4K, gives the reframer room to work.

## Applying it to travel, family and wedding footage
- **Travel:** after locking the 16:9 film, auto-reframe a 9:16 Reel. Use Faster Motion for walking or drone tracking shots and Slower Motion for landscapes. On wide landscapes, check whether the AI has picked something odd, like a tourist, as the "subject".
- **Family:** kids move unpredictably. Use Faster Motion, then fix the keyframes where it loses them.
- **Weddings:** a 9:16 teaser for the couple to share. For first dance and aisle shots with two subjects, check it isn't cutting one person off. Two-person framing is where auto-reframers struggle most.
