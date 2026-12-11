# GoPro GPMF parser: raw gyro/accel/GPS from GoPro files (shake scoring from sensors)

- **Author:** GoPro (David Newman et al.), dual Apache-2.0/MIT
- **Source:** https://github.com/gopro/gpmf-parser
- **Type:** Official format spec + C reference parser + demo tool
- **Why it is well regarded:** It is the primary spec for GoPro's KLV metadata. Gyroflow, exiftool and third-party telemetry tools all follow it.

## Format essentials
- KLV records, big-endian, 32-bit aligned. Nesting is `DEVC` (device) > `STRM` (stream) > sensor FourCC.
- `SCAL` is a divisor for the following raw integers. `SIUN` holds SI units. These "sticky" values repeat in every payload so cut clips still decode.
- In MP4 it lives in a `meta` track named "GoPro MET" with sample description `gpmd`. Payload timing comes from the stco/stsz/stts boxes.

## Sensor FourCCs and rates
| FourCC | Meaning |
|---|---|
| `GYRO` | 3-axis gyro, rad/s |
| `ACCL` | 3-axis accel, m/s^2 |
| `GPS5` / `GPS9` | lat, lon, alt, speeds (+ time, DOP, fix on GPS9, HERO11+) |
| `CORI` / `IORI` / `GRAV` | camera and image orientation quaternions, gravity (HERO8+, at video frame rate) |
| `TSMP` | total samples, used to derive the true rate |

- Nominal rates: HERO5 ACCL ~200 Hz and GYRO ~400 Hz; HERO6 200/200 Hz. GPS is ~18 Hz on HERO5 and 10 Hz on HERO11.
- HERO12 has no GPS; HERO13 brings back GPS9.
- Axis order differs by model (e.g. HERO5 Z,X,Y; HERO6 Y,-X,Z).
- **Measured rates drift.** One example clip showed 201.9 Hz and 403.8 Hz. Derive the real rate from `TSMP` and track timing.

## Tools
```bash
cd demo && make && ./gpmfdemo ../samples/hero8.mp4      # summary; add -g for sample values
docker run runsascoded/gpmf-parser samples/hero8.mp4      # no build needed
```
API: `GPMF_Init`, `GPMF_FindNext(ms, STR2FOURCC("GYRO"), ...)`, `GPMF_ScaledData` (returns scaled doubles).

## Shake score from gyro (DIY)
1. Extract GYRO samples (gpmfdemo, `exiftool -ee`, or a Python GPMF reader).
2. Compute angular speed `w = sqrt(gx^2 + gy^2 + gz^2)` (rad/s).
3. High-pass it, e.g. subtract a 1 s moving average, so deliberate pans don't count as shake.
4. Per video-frame window, take the RMS of the high-passed `w`. Shots whose median RMS is in the top decile of your footage are "wobbly".
5. This is far cheaper and more reliable than optical flow when the data exists, and it is exactly the signal Gyroflow uses to stabilise.

## Limitations
- The C parser only decodes GPMF payloads. Pulling the track out of the MP4 is up to the demo or your own MP4 reader.
- GPS lock can take time at the start of a clip. Check `GPSF` (fix) and `GPSP` (DOP x100; under 500 is good).
