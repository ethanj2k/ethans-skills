# Premiere Pro: Speech to Text, Text-Based Editing, Filler-Word and Pause Removal

- **Publisher:** Adobe (official docs), with an independent walkthrough from RedShark News
- **Sources:**
  - RedShark News, "How to delete pauses and filler words with text-based editing" (Shiv Rajagopal, Dec 2023): https://www.redsharknews.com/how-to-delete-pauses-and-filler-words-with-text-based-editing (fetched)
  - Adobe Help, "Detect and delete pauses in transcripts in Premiere": https://helpx.adobe.com/premiere/desktop/edit-projects/edit-video-using-text-based-editing/detect-and-delete-pauses-in-transcripts.html (exists, confirmed by search; direct fetch returned 403)
  - Adobe Community beta announcement, "Filler words and other Text-Based Editing updates": https://community.adobe.com/t5/premiere-pro-beta-discussions/now-in-beta-filler-words-and-other-text-based-editing-updates-in-premiere-pro/m-p/14084589 (confirmed by search)
- **Type:** Official feature docs plus an independent tutorial
- **Cost:** Included with a Premiere (Creative Cloud) subscription. Transcription runs locally once the language pack is installed.
- **Why it's well regarded:** It is the most widely used transcript-driven editor inside a professional NLE. You can cut by deleting words, and everything stays non-destructive in a normal Premiere sequence.

## What it does
Premiere transcribes clips (Speech to Text) and shows the result in the **Text panel > Transcript** tab. Each word is tied to its timecode, so selecting text selects media. Deleting, copying or inserting text edits the sequence. The transcript also shows filler words ("um", "uh") and pauses, and you can bulk-filter and delete them.

## Workflow
1. **Transcribe**
   - *At import:* the new-project import screen has an **Automatic transcription** option on the right. Choose the language and whether to detect speakers.
   - *Later:* select clips or a sequence, open **Window > Text**, go to the **Transcript** tab and click **Transcribe**.
   - Long clips and large selections take longer. Sequences transcribed before filler-word detection was added need to be re-transcribed before fillers are flagged.
2. **Clean the transcript.** Rename "Speaker 1/2" to real names. Fix mistranscribed proper nouns: place names on a travel shoot, and couple and family names at a wedding.
3. **Rough-cut by text.** Highlight a sentence in the source transcript and insert or overwrite it into the sequence. In the sequence transcript, delete text to remove media. Premiere ripples the gap closed.
4. **Find and remove pauses and fillers.** Click the **filter** icon next to the transcript search field and choose **Text, Filler words, Pauses** or **Speakers**. Premiere highlights every match. Then pick one of:
   - **Delete** removes one instance; **Delete all** removes every match.
   - **Extract** removes the media and closes the gap (ripple). **Lift** removes it and leaves a gap.
5. **Tune what counts as a pause or filler.** In the transcript overflow menu, **Transcript view options** sets the minimum pause length and turns the display of fillers, pauses, speakers and low-confidence words on or off. Raise the pause threshold so only long dead air gets flagged.
6. **Smooth jump cuts.** On locked-off talking heads, apply **Effects > Video Transitions > Dissolve > Morph Cut** over the joins and wait for background analysis to finish. Adjust its duration if faces warp.

## Settings and tips
- Review before you click Delete all. Some pauses carry emotion, such as a breath before a vow or a laugh landing. RedShark warns that bulk pause removal also strips silences that were meant for effect.
- Filler detection is not perfect. A sentence-opening "so" or "like" sometimes carries meaning. Click each flagged word to hear it in context.
- Work in two passes. First delete whole unusable sections, then fine-tune individual words.
- For narrative or multi-track work, RedShark suggests cleaning the dialogue first and adding picture afterwards.
- One third-party guide claimed there is no bulk pause removal. Adobe's own documentation lists Pauses as a filter you can bulk-delete, so check which options your version shows.

## Limitations
- Transcript editing only acts on media in a sequence, or on the source clip being viewed. It does not search your whole library. Use Media Intelligence search (see `premiere-pro-media-intelligence-search.md`) for that.
- Accuracy drops with wind noise, music beds, crowds and overlapping speakers, which is typical of wedding receptions and street travel footage.
- It hears words, not quality. It cannot tell a good take from a fluffed one unless the words differ.

## Applying it to travel, family and wedding footage
- **Travel vlogs:** transcribe every piece to camera, then search the transcript for a place name to pull all the "we're now in Kyoto" lines into a stringout.
- **Family interviews** (grandparents' stories, kids' birthday messages): delete fillers lightly. Keep natural pauses, because over-tightening makes elderly speakers sound robotic.
- **Weddings:** transcribe vows, speeches and readings to build an audio-led highlight film, finding the best lines by text and laying B-roll over them. Never bulk-delete pauses in vows. Remove them by hand only where they drag.
