# Final Cut Pro 11 to 12.3: Transcribe/Generate Captions, Magnetic Mask, Auto Mask, Match Color, Edit Detection, Smart Conform

- **Publisher:** Apple; reviewed by Iain Anderson (ProVideo Coalition)
- **Sources:**
  - ProVideo Coalition, "Surprise! It's Final Cut Pro 12.3" (Iain Anderson): https://www.provideocoalition.com/surprise-its-final-cut-pro-12-3/ (fetched)
  - Apple Newsroom, "Final Cut Pro 11 begins a new chapter": https://www.apple.com/newsroom/2024/11/final-cut-pro-11-begins-a-new-chapter-for-video-editing-on-mac/ (confirmed by search)
  - Newsshooter, "Final Cut Pro 11 features Magnetic Mask, Transcribe to Captions and more": https://www.newsshooter.com/2024/11/13/final-cut-pro-11-features-magnetic-mask-transcribe-to-captions-and-more/ (confirmed by search)
  - Larry Jordan, "New Features in Apple Final Cut Pro 12.3": https://larryjordan.com/articles/new-features-in-apple-final-cut-pro-12-3/ (confirmed by search)
- **Type:** Independent hands-on review plus release coverage
- **Cost:** Included with FCP. Caption features need Apple silicon and are US English only.
- **Why it's well regarded:** Anderson called Auto Mask "the hero feature" of 12.3. These tools cover captions, secondary colour, shot matching and edit detection without leaving FCP.

## Transcribe to Captions (FCP 11) and Generate Captions (FCP 12.3)
- FCP 11 (Nov 2024) introduced **Transcribe to Captions**, which generates closed captions with an Apple-trained language model.
- 12.3 adds **Generate Captions**: right-click timeline clips to create either closed captions or burned-in **subtitles**. You can set font, size and colour, add basic word-by-word highlighting, and convert existing closed captions into subtitles.
- Subtitles are ordinary titles with a new "Subtitles" role. Cmd-Left/Right Arrow jumps between them. To restyle all of them, select them all and double-click a single-text-element title in the Titles browser.
- Anderson's view: "not groundbreaking, but integrated well". Burned-in subtitles are poor for accessibility but necessary for Reels and TikTok.

## Magnetic Mask (FCP 11)
- Isolates people and objects without green screen or roto. It needs a short analysis pass. Combine it with colour corrections or effects. In Motion 6, Anderson found it faster than Resolve's Magic Mask and After Effects' Roto Brush.

## Auto Mask (12.3)
- Add a colour correction or effect, click the new mask icon in its header, choose **Auto Mask**, and pick from the detected masks: people and parts (hair, clothing, skin, lips, mouth, teeth, eyes, eyebrows), foreground/background, sky, foliage, cats, dogs.
- Blur, shrink or expand masks, apply corrections inside or outside them, and combine or subtract masks. For example, an expanded, blurred eye mask minus a plain eye mask gives a halo around the eyes. Stacked corrections can be pasted across interview clips and adapt to each shot.
- **Limits:** it detects frame by frame, so a missed frame flickers. Eye masks vanish during blinks. Small or distant subjects flick in and out. It works best when a person dominates the frame. For hard shots, stack masks or use Magnetic Mask.
- Plays back in roughly real time.

## Match Color (12.3)
- It now adds an editable correction with the same sliders as Color Adjustments, pre-set to match a chosen reference frame. You can pick a new source at any time. Previously it was accept-or-reject only.
- New **Super Highlights** slider (affects roughly 70 IRE and up) to recover hot skies and windows.

## Edit Detection (12.3)
- Put a rendered, edited video on a timeline and choose **Trim > Detect Edits** (Shift-E). It adds through-edits at each cut. There are no settings. Anderson found it "reliable enough to be useful", and it is also available on iPad.

## Smart Conform (older)
- Neural Engine reframing for square and vertical versions of a project. Other ML tools include Enhance Light and Color, Smooth Slo-Mo and Voice Isolation.

## Applying it to travel, family and wedding footage
- **Travel:** Match Color evens out a phone, action cam and mirrorless camera shooting the same scene. Use Super Highlights for blown skies. Auto Mask "sky" lets you deepen the sky separately. Use Generate Captions with burned-in subtitles for Reels.
- **Family:** Edit Detection splits an old exported family DVD or slideshow into clips you can recut. Auto Mask "dog"/"cat" for pet shots.
- **Weddings:** Match Color across ceremony cameras. Use an Auto Mask skin correction pasted across all speech clips. Check veils and hair for mask flicker.
