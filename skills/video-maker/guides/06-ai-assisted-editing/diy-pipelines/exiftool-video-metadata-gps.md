# ExifTool for video metadata, GPS tracks and embedded sensor data

- **Author:** Phil Harvey
- **Sources:** https://exiftool.org/geotag.html (geotagging and inverse geotagging); https://exiftool.org/TagNames/GoPro.html (GoPro GPMF tags)
- **Type:** Official tool documentation
- **Why it is well regarded:** It is the de facto standard metadata reader and writer. It understands QuickTime/MP4 atoms, maker notes and **timed metadata streams** (GoPro GPMF, DJI, dashcams) that ffprobe ignores.

## Cataloguing commands
```bash
# Everything, grouped, as JSON (one record per file) for a catalogue DB
exiftool -json -G1 -n -api LargeFileSupport=1 -r /footage > meta.json
# Just the essentials
exiftool -csv -r -CreateDate -Duration -ImageSize -VideoFrameRate \
  -Make -Model -GPSLatitude -GPSLongitude -n /footage > meta.csv
# Embedded/timed metadata (GoPro gpmd, etc.) needs ExtractEmbedded
exiftool -ee -G3 -n GX010123.MP4
```
- `-n` gives numeric output (decimal degrees, seconds). `-G1`/`-G3` show the group or document of each tag, which separates per-sample embedded values (`Doc1`, `Doc2`...).

## GPS track from a video (inverse geotagging)
```bash
# Full track needs -ee3 (per the geotag page); gpx.fmt ships in the fmt_files dir of the distribution
exiftool -p gpx.fmt -ee3 GX010123.MP4 > track.gpx
exiftool -p kml.fmt -ee3 GX010123.MP4 > track.kml
# Only files that have GPS, in time order
exiftool -r -if '$gpsdatetime' -fileOrder gpsdatetime -p gpx.fmt /footage > all.gpx
# Use a video's track to geotag photos from the same trip
exiftool -geotag GX010123.MP4 /photos
```
- The `.fmt` file must be in the current directory or given with a path.
- The output GPX is invalid if latitude or longitude is missing.

## GoPro GPMF tags (read-only, need `-ee`)
- `ACCL` accelerometer (m/s^2), `GYRO` gyroscope (rad/s), `GRAV` gravity vector, `CORI`/`IORI` camera and image orientation quaternions, `MAGN`.
- `GPS5` (lat, lon, alt, 2D speed, 3D speed; speeds are converted to km/h on extraction). `GPS9` adds GPSDateTime, DOP and fix mode. Also `GPSU`, `GPSF`, `GPSP`.
- Camera info: `MINF` model, `FMWR` firmware, `CASN` serial. Image settings: Protune, ISO, `SHUT` exposure, VFOV lens mode, EIS state.

## Timezone gotcha
QuickTime `CreateDate` is **supposed** to be UTC but many cameras write local time. When geotagging or ordering footage from mixed devices, set `-api QuickTimeUTC` only for devices that really write UTC. Otherwise give an explicit offset, e.g. `"-Geotime<${CreateDate}-05:00"`. Phones usually write UTC; many action cams and camcorders write local time.

## Pipeline uses
- **Sort and dedupe:** CreateDate + Duration + Model gives a timeline of the whole trip across devices.
- **Places:** reverse-geocode the first and median GPS fix of each clip to tag the location. Cross-check against OCR'd signs.
- **Speed and motion:** GPS5 speed spikes mark the "action" portions of a ride or drive.
- **Shake:** GYRO magnitude is a direct shake score (see `gopro-gpmf-parser.md` and `gyroflow.md`).
