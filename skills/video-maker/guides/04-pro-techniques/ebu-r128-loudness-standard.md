# EBU R 128 - Loudness Normalisation and Permitted Maximum Level

- **Author / publisher:** European Broadcasting Union (PLoud group); summary via Wikipedia
- **Source:** https://en.wikipedia.org/wiki/EBU_R_128 (which cites the official EBU R 128 v4.0 document and Tech 3341-3344)
- **Type:** Broadcast standard (summary)
- **Why it's well regarded:** The standard that ended the broadcast "loudness war" in Europe; basis of most loudness meters (EBU Mode) and the conceptual basis for streaming normalisation.

## Key numbers
- **Target:** **-23 LUFS** integrated over the whole programme (all content, not just dialogue). In EBU Mode, -23 LUFS = **0 LU**.
- **Tolerance:** +/-0.5 LU (+/-1 LU allowed for live).
- **Max true peak:** **-1 dBTP** (some broadcasters stricter, e.g. -3 dBTP for data-reduced formats).
- **Loudness Range (LRA):** a statistic of loudness variation; R128 sets no maximum (some broadcasters do).
- **Measurement (EBU Tech 3341 / ITU-R BS.1770):** Momentary 400 ms, Short-term 3 s, Integrated whole programme. Gating (integrated only): absolute gate -70 LUFS, relative gate 10 LU below the running integrated level.
- Companion docs: Tech 3341 (metering), 3342 (LRA), 3343 (production guidelines), 3344 (distribution).
- LUFS = LKFS (same unit, different naming).

## Streaming context (from the same page)
- -14 LUFS: YouTube, Spotify, Tidal, Amazon Music; -16 LUFS: Apple Music. YouTube and Tidal only turn loud content down.

## History
- First issued 2010, revised 2020; written into law across Europe from ~2012. Normalising by loudness rather than peak removed the incentive to over-compress.

## Takeaway
- Use a meter in **EBU Mode** for any deliverable. Broadcast = -23 LUFS; web = -14 LUFS; true peak always below -1 dBTP.
