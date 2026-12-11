# 5 Tips for Getting Perfect Skin Tones in DaVinci Resolve

- **Author / publisher:** Cullen Kelly, Frame.io Insider
- **Date:** 5 October 2020 (updated 18 December 2023)
- **Source URL:** https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/
- **Type:** Colour grading tutorial

## Why it's well regarded
Cullen Kelly is a working Hollywood colourist and one of the most respected colour educators online. Skin tone is *the* make-or-break element of a wedding grade, because faces are what couples and families look at. This is the go-to method used across the industry.

## Techniques

### 1. Use a colour-managed workflow
- Map each camera's log space (Sony S-Log3, ARRI LogC, RED Log3G10 and so on) to your display space with a colour-managed pipeline (ACES, DaVinci Wide Gamut / RCM, or CSTs).
- Kelly says this removes "60 to 70% of the 'problems' in a grade." It matters at weddings, where two or three different camera bodies are common.

### 2. Check skin on the vectorscope, isolated
1. Add a new node and draw a **circular power window over clean, well-lit skin** (forehead or cheek), excluding hair, eyes, mouth and background.
2. Turn on **Highlight mode** (the magic wand at the top left of the viewer) so scopes read only that area.
3. In the vectorscope settings (slider icon, top right), enable **"Show Skin Tone Indicator."**
4. Neutral skin should sit **on the line**, not drift far left (yellow/green) or right (magenta/red).
- With colour management, put this checking node **after** the output transform and make corrections **before** it.

### 3. Fix with the broadest tool first
- Fix the cause, not the symptom. If skin sits right of the line (magenta bias), add **green in the primaries** (gain/offset) before reaching for secondaries.
- Escalation order:
  1. Primaries
  2. Custom curves
  3. **Hue vs Hue** curves
  4. A **minimal HSL qualifier**. Set ranges by hand starting with luminance, rather than with the eyedropper, which makes selections too narrow and causes chatter.

### 4. Split-tone along the skin line
1. On the Edit page, add a **Grey Scale** generator, make it a compound clip called "Ramp", and select it on the Colour page.
2. Set **Lum Mix to 0** and un-gang the YRGB custom curves.
3. **Highlights:** add points near the top of red and green and raise both. Adjust the ratio until the trace moves *along* the skin tone line, then soften.
4. **Shadows:** add points near the bottom of blue and green and raise them.
5. Copy the node to shots, or apply it globally. This gives the warm-highlights, cool-shadows look without pushing faces off-hue.

### 5. Compress nearby hues (the "bumper")
- Using a shot with a ColorChecker, in **Hue vs Hue**:
  - sample the orange-yellow patch and **raise it 7 to 8 degrees**;
  - sample the orange patch and **lower the middle point 5 to 6 degrees**.
- This gently pulls skin hues toward the line from both sides. Apply it per shot or globally.

## Caveat
Scopes guide, eyes decide. You can deliberately move skin off the line for stylised looks (colour washes, mood), but at a wedding you almost always want natural, flattering skin.

## Takeaways
- Colour-manage mixed cameras.
- Isolate skin, check it on the vectorscope, and fix with primaries before secondaries.
- A hue-compression "bumper" keeps faces consistent across a whole wedding.
