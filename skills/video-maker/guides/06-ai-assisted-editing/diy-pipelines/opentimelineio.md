# OpenTimelineIO (OTIO): the interchange format for generated edits

- **Author:** Academy Software Foundation (originally Pixar), Apache-2.0
- **Sources:** https://opentimelineio.readthedocs.io/en/latest/tutorials/quickstart.html ; adapters page (tutorials/adapters.html); `docs/tutorials/otio-timeline-structure.md` and `otiotool.md` in https://github.com/AcademySoftwareFoundation/OpenTimelineIO
- **Type:** Official docs
- **Why it is well regarded:** It is the industry-standard, NLE-neutral editorial timeline API. Generate one `.otio` and convert it to EDL, FCP7 XML, FCPXML, AAF or Kdenlive. PySceneDetect (`save-otio`) and agent projects (OdakK) emit it directly.

## Install and adapters
```bash
pip install opentimelineio                 # core: otio_json (.otio), otiod, otioz bundles
pip install OpenTimelineIO-Plugins         # cmx_3600 (EDL), fcp_xml, AAF, ale, svg, xges, burnins...
# separately installed adapters: fcpx_xml (FCPXML), kdenlive, hls_playlist
```

## Data model (from the timeline-structure doc)
`Timeline` > `Stack` (tracks, bottom to top) > `Track` (clips, gaps and transitions spliced end to end) > `Clip` > `media_reference` (`ExternalReference(target_url, available_range)`).
Times are `RationalTime(value, rate)`; ranges are `TimeRange(start_time, duration)`. Image tracks composite in painter order. Audio tracks sum.

## Building a cut from your selector (sketch using the documented classes)
```python
import opentimelineio as otio
RT, TR = otio.opentime.RationalTime, otio.opentime.TimeRange
fps = 30000/1001
tl = otio.schema.Timeline(name="Trip highlights")
v = otio.schema.Track(name="V1", kind=otio.schema.TrackKind.Video)
tl.tracks.append(v)
for path, t_in, t_out in selected:            # seconds from your EDL
    ref = otio.schema.ExternalReference(target_url=f"file://{path}")
    sr = TR(RT(round(t_in*fps), fps), RT(round((t_out-t_in)*fps), fps))
    v.append(otio.schema.Clip(name=path.split("/")[-1], media_reference=ref, source_range=sr))
otio.adapters.write_to_file(tl, "cut.otio")
otio.adapters.write_to_file(tl, "cut.edl")     # needs plugins (cmx_3600)
```

## otiotool (CLI)
```bash
uvx --from opentimelineio otiotool -i cut.otio --list-clips --stats
otiotool -i cut.otio --verify-media --verify-ranges
otiotool -i a.otio b.otio --concat -o both.otio
otiotool -i cut.otio --relink-by-name /footage -o relinked.otio
otiotool -i multitrack.otio -trim 20 30 --video-only -o out.otio
```
It runs in phases: input, filter, combine (`--stack`/`--concat`), flatten, relink, redact, inspect, output. The output format comes from the file extension.

## Tips
- Use integer frame counts at the true rational rate (30000/1001, not 29.97) to avoid drift.
- OTIO describes the edit but does not render. Render it yourself with ffmpeg (per-clip extract + concat), or open it in Resolve or Kdenlive.
- The CMX 3600 EDL adapter has format limits (reel names, single video track). Prefer FCPXML or OTIO for anything complex.
