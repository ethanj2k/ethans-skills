# vhs-decode FAQ (RF capture of VHS, Hi8, Betamax and more)

- **Author / publisher:** vhs-decode project contributors (open source, sibling of ld-decode)
- **Source URL:** https://github.com/oyvindln/vhs-decode/wiki/FAQ
- **Type:** Open-source project wiki

## Why it is well regarded
The current state of the art in hobbyist/archival tape capture. It is increasingly recommended on VideoHelp and archival forums as an alternative to hunting for expensive line/frame TBCs, and its outputs exceed traditional S-Video capture.

## Concept
- Instead of capturing the VCR's composite/S-Video output (which passes through the deck's own filtering/sharpening chips), tap the **raw FM RF signal** inside the deck after the head pre-amp and decode it in software - like shooting RAW. A software TBC replaces hardware TBCs.
- Motto: "Capture today, decode forever" - re-decode later with better software without touching the tape again.

## Hardware (approx. USD)
- Almost any working VCR/camcorder deck can be tapped (~30 min once test points are found).
- Capture devices: CX cards ($16-35), Clockgen mod (~$120, recommended for beginners - synchronised video + HiFi + linear audio), MISRC ($250-300), Domesday Duplicator ($280-350). Total ~$60-300 plus cables/amps.
- VHS needs two RF channels (video + HiFi audio); linear audio needs separate baseband capture.

## Workflow
1. Tap deck -> 2. capture RF -> 3. decode to `.tbc` (luma + chroma) -> 4. auto-align audio -> 5. inspect/adjust levels in `ld-analyse` -> 6. `tbc-video-export` to a video file (dropout correction included) -> 7. post-process (deinterlace etc.) and archive.

## Storage and archive formats
- **Archive the FLAC-compressed RF** (~150-600 MB/min) plus JSON metadata - this is the true master.
- `.tbc` intermediates (1.7-4.2 GB/min) can be regenerated; record the decode command and software version.
- Exported **FFV1 MKV** (~450-800 MB/min) is the lossless video master for editing.

## Pros / cons
- Pros: quality claimed above high-end S-VHS decks with TBCs; handles LP/EP and unstable tapes; unlimited re-decodes; free and cross-platform.
- Cons: opening and possibly soldering the VCR; slow decode (2-15 fps); big storage (~19 GB/hour NTSC even compressed); 1-2 hours of reading to start.
