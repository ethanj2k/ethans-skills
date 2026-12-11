# The Essential Guide to LUTs

- **Author / publisher:** Cullen Kelly, Frame.io Insider (Aug 2019)
- **Source:** https://blog.frame.io/2019/08/12/luts-101/
- **Type:** Article / technical reference
- **Why it's well regarded:** The clearest explanation of what LUTs can and cannot do, by a colourist/image scientist - essential reading before buying "cinematic LUT packs".

## What a LUT is
A lookup table: a list of values that remaps an image's contrast and/or colour. Three traits:
- **Sampled** - it stores values at intervals and interpolates in between.
- **Automatic** - applies identically to 1 or 1,000 shots.
- **Dumb** - it cannot know what image it's receiving or what you want. "We have to go to it; it will not come to us."

## 1D vs 3D
- **1D LUT:** grayscale/curves only (contrast, gamma transforms). Cannot do hue shifts. Typically 1,024-65,536 samples.
- **3D LUT (cube):** remaps RGB jointly - can do hue/saturation changes. Typically **17-33 points per axis** (4,913-35,937 samples). Up-sampling 17->33 adds nothing.

## Input/output
- Every LUT expects **one specific input** (e.g. ARRI LogC/AWG) and produces **one fixed output** (e.g. Rec.709). Feed it the wrong thing and you get erratic hues, clipping and artefacts.
- To use, say, the ARRI LUT on Sony/Canon log, first convert the footage to LogC/AWG with a proper transform.

## Three kinds
- **Technical:** accurate maths between standards (LogC->linear, Rec.709->P3, display calibration). Not for creative use.
- **Creative ("look"):** aesthetics only (bleach bypass, film emulation, skin sweetening) - same input and output space; still needs balanced input.
- **Hybrid:** technical + creative, e.g. manufacturer "LogC to Rec709" LUTs that also add highlight roll-off and saturation mapping.

## Where in the pipeline
- **Proxies/dailies:** bake a technical/hybrid LUT so editors see normal-looking footage.
- **Final look:** Kelly places his hand-built look LUT at the **very end of the chain**, like a "print stock", giving uniform contrast/palette; balance each shot underneath it.

## Limitations
- **Destructive:** interpolation can't be perfectly reversed; values outside range clip - lost highlight/shadow detail can't be recovered downstream.
- **Black box:** bad and good LUTs look alike until something breaks late.

## Checklist before using any LUT
1. Is this a job for a LUT (repeatable) or a human (adaptive)?
2. Is it the right LUT?
3. Do I know its exact input and output?
4. Am I using it for its intended purpose?
5. Have I stress-tested it on varied images?

## Takeaways for personal/travel/event video
- For phone/mirrorless log footage: first a correct technical conversion (CST or the manufacturer LUT for *your* profile, e.g. S-Log3/S-Gamut3.Cine -> Rec.709), *then* balance, *then* any creative look.
- Never stack a creative LUT directly on raw log; never use a LUT made for a different camera profile.
- Set exposure and white balance *before* the LUT so it isn't fed out-of-range values.
