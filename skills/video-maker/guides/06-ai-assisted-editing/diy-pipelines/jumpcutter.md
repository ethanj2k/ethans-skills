# jumpcutter (carykh): the original silence-speedup script

- **Author:** Cary Huang (carykh), MIT
- **Source:** https://github.com/carykh/jumpcutter (explainer video linked from the README: youtube.com/watch?v=DQ8orIurGxw)
- **Type:** Python script (historical, unmaintained)
- **Why it is well regarded:** It popularised the idea (2019, about 3k stars) of automatically speeding up or cutting silent parts of lecture or vlog footage. auto-editor and many derivatives grew from it.

## How it works (as documented)
- It shells out to ffmpeg, dumps **every frame to a temp folder as an image**, analyses audio loudness per frame, then rebuilds the video with silent stretches sped up and sounded stretches at normal speed.
- The README itself doesn't document the CLI flags. Run `python jumpcutter.py -h` to see them; versions vary.

## Status and limitations
- The author states he won't actively update the repo. The README points to jumpcutter.com as a more polished successor.
- Long videos use huge temp disk space. The author reports 17 minutes was fine.
- Tested only on Ubuntu 16.04 and Windows 10.
- **Use auto-editor instead** for anything real: it is faster, maintained and exports NLE timelines. jumpcutter is included here for lineage and for its readable code.
