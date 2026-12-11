# Gyroflow: gyro-data stabilisation (GUI, CLI and NLE plugins)

- **Author:** Adrian Eddy (AdrianEddy) and contributors, GPLv3 (with an App Store exception)
- **Sources:** https://github.com/gyroflow/gyroflow ; docs https://docs.gyroflow.xyz/app/ (Basic Usage, Stabilization, Command Line (CLI))
- **Type:** Open-source application + documentation
- **Why it is well regarded:** It uses **recorded motion data** instead of estimating motion from pixels. That gives gimbal-like results that work in low light, with moving subjects and through rolling-shutter wobble, where image-based stabilisers fail. It is GPU accelerated, with official lens profiles for GoPro, Sony, DJI and Insta360.

## Supported motion sources (highlights)
- GoPro HERO5+ (including Hypersmooth-stabilised Hero8+ clips), many Sony bodies (a1, a7 IV, a7S III, FX3/6/9, ZV-E1, a6700; including IBIS/OIS metadata).
- Insta360 (OneR/RS, GO, Ace/Ace Pro), DJI (Action 2-6, Avata, O3/O4, Neo...), BRAW, RED, some Canon, Freefly Ember.
- Betaflight/ArduPilot logs, phone sensor-logger apps, `.gcsv` and CAMM. An external logger (phone, flight controller, esp-gyrologger) can be mounted on cameras without a gyro.

## Workflow essentials
1. **Load video.** Check that the detected fps is the *real capture* rate (e.g. 119.88 for 120 fps played at 30). Set rotation if the camera was mounted sideways.
2. **Lens profile.** Built-in or calibrated. Profiles scale across resolutions only if aspect ratio and sensor area match.
3. **Motion data** loads automatically, or from an external file.
4. **Sync.** Most cameras need a measured time offset. GoPro 8+ and DJI usually "just work". The docs give a troubleshooting order: sync, then lens profile, then rolling-shutter value.
5. **Stabilisation settings** (docs recommendations):
   - Algorithm **Default** (they say it suits "99.5%" of cases). Fixed camera and Plain 3D cause the "black video" and "excessive zoom" complaints.
   - **Smoothness 0.5** default. Higher means smoother but more zoom.
   - **FOV 1.0.** Use **Dynamic zooming**, with a 2-5 s zoom speed, or 20-30 s for a steadier crop.
   - **Horizon lock** is optional and keyframeable. It adds zoom.
   - **Rolling shutter:** set the frame readout time. It is automatic for Sony, GoPro, Insta360, DJI and BRAW. Re-sync after changing it.

## CLI (scriptable batch stabilisation)
```bash
gyroflow GX010123.MP4 --preset mypreset.gyroflow -t _stab -f
gyroflow *.MP4 -j 2 -p "{ 'codec': 'H.265/HEVC', 'bitrate': 150, 'use_gpu': true, 'audio': true }"
gyroflow clip.mp4 -s "{ 'search_size': 3, 'processing_resolution': 720 }"     # sync params
gyroflow --watch /footage/incoming/                                             # auto-stabilise new files
gyroflow clip.mp4 --export-metadata 3:camera.json                               # dump gyro/orientation, no render
gyroflow clip.mp4 --export-project 2                                            # write .gyroflow project incl. gyro
```
- The docs' inline-JSON examples double the braces (`{{ ... }}`) because of templating on the docs page. In a real shell, use single braces and quote the whole string.
- Flags: `-f` overwrite, `-j` parallel renders, `-t` filename suffix, `-p` output params, `-s` sync params, `--preset` (file or inline JSON), `-g` external gyro file, `-r` rendering GPU type, `--no-gpu-decoding`, `--stdout-progress`, `-d` action when done.

## Pipeline uses
- **Shake scoring:** `--export-metadata 3:camera.json` gives original vs stabilised quaternions and Euler angles per frame. The angular velocity of the *original* orientation is a clean shake metric (see `gopro-gpmf-parser.md`).
- **Stabilise only selected shots:** export a project or preset once per camera, then batch-render only the clips your selector kept.
- **No-transcode NLE route:** the OpenFX (DaVinci Resolve), Adobe and Final Cut Pro (Gyroflow Toolbox) plugins apply the stabilisation inside the editor.

## Limitations
- It needs motion data and a correct lens profile. Without them, fall back to vid.stab.
- In-camera EIS footage (except supported Hypersmooth cases) can't be re-stabilised accurately. Record with EIS off when you plan to use Gyroflow.
