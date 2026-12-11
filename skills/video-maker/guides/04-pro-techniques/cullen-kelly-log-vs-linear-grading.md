# Cullen Kelly: When Should You Color Grade in Log vs. Linear?

- **Author / publisher:** Cullen Kelly, Frame.io Insider (Aug 2024)
- **Source:** https://blog.frame.io/2024/08/05/when-should-you-color-grade-in-log-linear/
- **Type:** Article / colour science applied to grading
- **Why it's well regarded:** Explains, with Resolve steps, *why* some grading moves look natural and others look muddy - a practical bridge from colour science to the grading panel.

## Rule of thumb
- **Log** behaves like human perception -> use it for **aesthetic, perceptual adjustments** (contrast shaping, looks, split-toning).
- **Linear** behaves like physical light -> use it for **corrective, physical adjustments** (exposure, white balance).
- Default working space: **DaVinci Wide Gamut / Intermediate** (a log space), scene-referred and colour-managed.

## Use log for
1. **Contrast shaping with a middle-grey anchor**
   1. Add a serial node; drag in a grey-patch generator (Kelly's free DWG exposure chart DCTL, total steps 1, ramp off).
   2. Add another serial node; in Custom Curves, gang channels.
   3. Eyedropper the grey patch to place a middle-grey anchor on the curve (for DWG/Intermediate mid-grey sits around 0.336).
   4. Delete the grey-patch node.
   5. Pull down below the anchor for richer shadows (often lift the very bottom slightly so blacks don't crush).
2. **Look development, e.g. cool shadows:** at timeline level, anchor mid-grey, un-gang, lower the bottom of the red curve -> shadows shift toward cyan.
3. **Lift vs gain split-tone:** in Primaries push **Gain north-west (warm)** and **Lift south-east (cool)** -> warm highlights / cool shadows (or reverse). Works in log, not in linear, because of the maths.

## Use linear for
1. **Exposure:** Offset in log lifts shadows faster than highlights ("milky" blacks, histogram gap above zero), forcing lift compensations. Instead use the **HDR palette Global wheel** (linear gain in photometric stops) - or a node with Gamma set to Linear and use Gain. Result: even exposure change, no fogging.
2. **White balance:** Offset in log cools shadows faster than highlights; the Global wheel in linear balances evenly.

## General tips
- Use skin tones as the reference when judging any adjustment.
- Prefer moves that don't create the need for compensating moves.
