# LAVE: LLM-Powered Agent Assistance and Language Augmentation for Video Editing (IUI 2024)

- **Authors:** Bryan Wang, Yuliang Li, Zhaoyang Lv, Haijun Xia, Yan Xu, Raj Sodhi (University of Toronto, Meta Reality Labs Research, UCSD)
- **Source:** https://arxiv.org/html/2402.10294v1 ; project page https://www.dgp.toronto.edu/~bryanw/lave/ ; DOI 10.1145/3640543.3645143
- **Type:** Peer-reviewed HCI research paper (system + user study)
- **Why it is well regarded:** It is the clearest published blueprint for "describe all the footage in language, then let an LLM agent search, storyboard and trim". Most hobby "AI agent edits my trip video" projects re-implement this architecture.

## Architecture
1. **Visual narration:** sample **1 frame per second** and caption each with a VLM (LLaVA v1.0 / Vicuna-13B, chosen over BLIP-2 for richer captions). GPT-4 then turns the caption list into a **title and summary per clip**. Every clip gets a numeric ID the LLM can refer to.
2. **Retrieval:** embed each clip's title and summary with `text-embedding-ada-002` (1536-d) in ChromaDB via LangChain. Queries are embedded the same way and ranked by cosine. The gallery is **re-sorted, not filtered**.
3. **Plan-and-execute agent:** the LLM outputs a GOAL plus numbered ACTIONS ("function: context"). The user approves each step. A function-calling model (gpt-4-0613) converts each action into a Python call. The agent functions are footage overview, idea brainstorming, retrieval and storyboarding.
4. **Storyboarding:** the input is the narrations of the clips on the timeline plus optional guidance ("indoor to outdoor"). The output JSON has `storyboard` (scene text) and `video_ids` (the new order).
5. **Trimming:** the input is a free-form command plus the per-second captions. The output JSON is `segment: [start, end, rationale]` in frame IDs, which means **1 s precision** at 1 fps sampling.
6. **Memory:** about 6k tokens of history, with the oldest turns dropped first. That fits roughly 40 clip descriptions in GPT-4's 8k window.
7. ffmpeg renders the final cut. The stack is React + Flask, with preprocessing on a V100.

## Findings (n=8, mixed novices and pros, own footage of 20+ clips)
- Retrieval was rated the most useful feature. Titles and summaries helped but were sometimes "a little wrong".
- Storyboard reasoning was sometimes plausible but artistically odd.
- **Trimming failed on things captions don't capture** (brightness, motion). That is a direct argument for adding numeric shake, blur and exposure scores to the text the LLM sees.
- Users wanted to choose between agent and manual control per task.

## Takeaways for a DIY build
- Language is the interface between footage and the LLM. Spend effort on good per-shot descriptions (caption + transcript + OCR + metrics).
- Keep a human approval step between plan and execution.
- Pass the LLM IDs and timecodes, never raw frames, and let deterministic code do the cutting.
- Its main limitations (context window, hallucination, 1 s trim granularity) are now partly eased by long-context VLMs, but snapping to shot and word boundaries is still needed.
