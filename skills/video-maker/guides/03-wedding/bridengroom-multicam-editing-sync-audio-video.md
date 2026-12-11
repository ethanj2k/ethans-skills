# Multicam Editing in DaVinci Resolve and Premiere Pro (Wedding Workflow)

- **Author / publisher:** Bride&Groom.video blog (wedding post-production studio)
- **Date:** Not stated
- **Source URL:** https://bridengroom.video/blog/multicam-editing-sync-audio-video/
- **Type:** Step-by-step tutorial

## Why it's well regarded
It's written by a studio that edits weddings for other filmmakers, so it deals with real wedding problems like echoey church audio and multiple recorders. It also shows a combined **Premiere-sync to Resolve-edit** pipeline that many wedding editors use.

## Why multicam
- Cutting each camera one after another means reviewing every angle separately, which costs **hours**. Multicam shows all angles together and pays off even with **two cameras**.
- AI camera-switching tools exist, but they still need clean synced audio first.

## Step 1: Sync (Premiere Pro plus PluralEyes)
The authors prefer Premiere for syncing because they find Resolve's audio analysis weaker on raw church recordings.
1. Put each camera on its own video track, in a decided camera order.
2. Put external recorders (lavs, soundboard feed) on separate audio tracks.
3. **Window > Extensions > PluralEyes > Synchronize.** This produces a new synced sequence.

## Step 2a: Multicam in Premiere
1. Select the synced video and **Nest** it.
2. Right-click, then **Multi-Camera > Enable**.
3. Add the **Toggle Multi-Camera View** button to the Program Monitor.
4. Click angles, or press number keys during playback to cut live.

## Step 2b: Multicam in Resolve (from the Premiere sync)
1. In Premiere: **File > Export > Final Cut Pro XML** of the synced sequence.
2. In Resolve: **File > Import > Timeline**, choose the XML, then OK.
3. Clean up: delete unneeded audio, recolour external audio clips so they're distinct from camera audio, and move everything to the timeline start.
4. **Duplicate the timeline**, rename it "multicam", right-click and choose **Convert Timeline to Multicam Clip**.
5. Drag the multicam clip into the original timeline, replacing the video.
6. Turn on **Dual Viewer Mode** and choose **Multicam** at the bottom left of the viewer.
7. Grid: **2x2** for up to 4 cameras, **3x3** for more.
8. Cut with clicks or number keys (1 = camera 1 and so on).

## Troubleshooting and tips
- **Always record scratch audio in camera**, even with external recorders. Sync depends on waveforms, and camera audio "doesn't have to sound good; it has to exist."
- When sync fails, check the failing clips for weak or missing scratch audio first. **Churches and echoey venues** are the usual culprits. Re-run those clips in a stronger sync tool, and line up the rest by hand on a visible waveform spike (a clap, a laugh, the officiant's first word).
- Treat AI switching as an add-on, not a replacement for a clean sync.
