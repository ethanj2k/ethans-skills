# How to Read Scopes in DaVinci Resolve: A Complete Guide

- **Author / publisher:** Edoardo Vojvoda, CROMO Studio
- **Source:** https://cromostudio.it/cromo-tips/how-to-read-scopes-in-davinci-resolve-a-complete-guide
- **Type:** Article / tutorial
- **Why it's well regarded:** Clear practical reference by a working colour studio; points readers to Darren Mostyn's parade-balancing video for deeper study.

## Opening scopes
- Lower-right on single-monitor layouts (scope icon); second screen on dual monitors; or Workspace > Video Scopes > On for a floating window. Make them big.

## Histogram
- 0 (black) left to 100 (white) right; bar height = pixel count.
- Piles at either end = clipping (lost detail may be irreversible). Quick exposure check only - says nothing about *where* in frame.

## Waveform (most useful)
- Brightness vertically (0-100) laid out left-to-right like the image, so you can locate elements (e.g. bright practicals show as spikes in the corresponding columns).
- Low-key shots: data near the bottom with a few spikes. High-key: most data above ~40-50%.
- **Display Qualifier Focus:** hover in the image to highlight those pixels on the scope.
- Use the Ansel Adams Zone System as a mental guide to where elements belong.

## RGB Parade
- Waveform split into R, G, B - for white balance and shot matching.
- **Neutral balance:** RGB Mixer -> disable Preserve Luminance -> adjust red and blue outputs until the three channel peaks (of something that should be white/grey) line up.

## Vectorscope
- Centre = no saturation; distance = saturation; hues go clockwise from red at top through magenta, blue, cyan, green, yellow.
- Traces reaching the edge push Rec.709 limits (check with CIE chromaticity view).
- **Skin tone indicator** (Vectorscope menu > Show Skin Tone Indicator): natural skin of any ethnicity falls along it. In the article's example skin sat left of the line (yellow cast) and was fixed by rotating hue with the **Offset** wheel.

## Takeaways
- Balance on the parade (whites/greys aligned), expose on the waveform (faces roughly mid-upper range, highlights not clipped), check skin on the vectorscope.
