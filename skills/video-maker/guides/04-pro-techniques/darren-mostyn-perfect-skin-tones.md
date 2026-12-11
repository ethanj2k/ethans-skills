# Darren Mostyn: How to Get Perfect Skin Tones (Resolve)

- **Author / publisher:** Darren Mostyn (professional colourist, Resolve educator), video featured on DVResolve.com (Jan 2024)
- **Source:** https://dvresolve.com/tutorial/perfect-skin-tones-mononodes/
- **Related:** Mononodes Utility DCTL: https://mononodes.com/utility-dctl/ ; Blackmagic forum discussion: https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=200665
- **Type:** Video tutorial (page lists the topics; watch the video for the steps)
- **Why it's well regarded:** Mostyn is a working colourist whose YouTube channel is widely recommended for in-depth, pro-level Resolve technique (scopes, skin, parade balancing). DVResolve curates top Resolve tutorials.

## Topics covered (per the page)
1. **Vectorscope skin tone indicator** - checking skin against the skin-tone line.
2. **Adjusting skin with power windows** - isolate faces and correct locally.
3. **Mononodes Utility DCTLs** - a skin tone indicator overlay that shows which pixels sit on the skin hue (the main focus of the video).
4. **Lightbox** - review many shots at once to check skin consistency across a scene.

## Practical workflow (from the page + forum discussion of this tutorial)
1. Enable the vectorscope **Show Skin Tone Indicator** (the "I-line", at roughly 10-11 o'clock); zoom the scope 2x for precision.
2. Isolate skin (power window around the face and/or HSL qualifier) in its own node to see only skin on the scope.
3. Rotate hue (or use hue-vs-hue / colour warper) so the skin trace sits on or close to the line; keep saturation moderate.
4. Forum tip: run a skin-indicator DCTL in grey mode as a check, correct in a separate node, then switch the DCTL off before rendering. (A free open-source alternative, "Skin Tone Util" in ra100/dctl-utils on GitHub, shows on-target pixels in yellow, under in green, over in magenta, using hue ~18 degrees.)
5. Use Lightbox to confirm all faces in the scene match.

## Caveat
The forum notes the indicator tool tells you *when* skin is right, not *how* to get there - you still need hue/saturation control skills.

## Takeaways for personal/travel/event video
- Faces are what viewers judge; fix skin first after the primary balance.
- Mixed light (tungsten reception + daylight windows) needs windowed/qualified skin corrections rather than a global push that ruins the rest of the frame.
