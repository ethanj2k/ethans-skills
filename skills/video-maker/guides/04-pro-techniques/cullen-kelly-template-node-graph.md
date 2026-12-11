# Cullen Kelly: A New Approach to Template Node Graphs in DaVinci Resolve

- **Author / publisher:** Cullen Kelly, Frame.io Insider (April 2024)
- **Source:** https://blog.frame.io/2024/04/01/new-resolve-template-node-graphs-color-grading/
- **Related:** Cullen Kelly's site and toolkit (free template node tree PowerGrade, DCTLs): https://cullenkellycolor.com/ and https://cullenkellycolor.com/toolkit/template-node-tree-powergrade
- **Type:** Article / colour-grading workflow
- **Why it's well regarded:** Kelly is a working colourist (Netflix/HBO series, Oscar-nominated features) and probably the most influential colour educator of the 2020s (YouTube, Frame.io series, courses, Contour/Genesis plugins). His "simple, consistent node tree + colour management" approach is the de facto modern Resolve methodology.

## Philosophy
- Use the **same simple node tree on every shot**; add capability without adding nodes.
- **Scene-referred, colour-managed workflow:** convert camera log into a big working space (DaVinci Wide Gamut Intermediate), grade there, convert to display at the end.
- **Grade underneath your look:** the creative look sits at timeline level and is *on* while you balance shots.
- Keep adjustments broad and simple; get exposure/contrast/balance right before saturation.

## The template (clip level): 5 nodes
**Top (primary) branch, serial:**
1. **Prime** - exposure + contrast ratio in one node.
   - Offset = exposure first; then Lift/Gamma/Gain for ratio (usually adjusted together by feel).
   - Custom Curves for problem shots (e.g. Option/Alt-click overexposed foliage to place a point, roll highlights down). Add a **second anchor point** so other tones don't move.
   - Optional: set node **Composite Mode = Luminosity** so tonal moves don't change hue/saturation (case by case; it can over-saturate).
2. **Balance** - overall colour balance. Set the node's **Gamma to Linear** and balance with **Gain**: spreads correction evenly across shadows/mids/highlights better than Offset.
3. **Saturation** - node **Colour Space = HSV**, disable channels 1 and 3, work on **Channel 2 (saturation)** with gamma/gain for a more filmic response than the Sat knob. Over-pushing gamma tears foliage. Saturation last - it's "a distraction" if reached for too early.

**Bottom (secondary) branch:** two placeholder nodes for windows, qualifiers, tracking - kept separate so keys aren't affected by the primaries. Example: a **Lum vs Sat** curve that lowers saturation in the brightest tones for a restrained, filmic highlight roll-off.

**Far right:** **Parallel Mixer** combining both branches.

## Colour management in nodes (not Project Settings)
- **Group pre-clip:** one group per camera format (e.g. "LogC3") containing the **input transform** (CST: camera log/gamut -> DaVinci Wide Gamut / Intermediate).
- **Clip level:** the template above.
- **Timeline level:** creative look (his Voyager LUT pack in the example) followed by the **output transform** to Rec.709.
- **Output gamma:** **2.2 for web/mobile delivery**, **2.4 (or as specified) for broadcast/streaming**.
- Viewer on a Mac: use a viewer LUT such as "MacOS Viewing Transform v1.3" for better accuracy on built-in displays - not a substitute for a calibrated reference monitor via an output card.

## Working tips
- If exposure is already fine, go straight to lift/gamma.
- On dark shots, get the *subject* right first; don't perfect the whole frame.
- If your adjustment barely differs from the original, reset the node and move on.
- After the first pass, revisit the three primary nodes for refinements.
