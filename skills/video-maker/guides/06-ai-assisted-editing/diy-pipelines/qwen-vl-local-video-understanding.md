# Qwen-VL (Qwen2.5-VL, now Qwen3-VL) for local video captioning and temporal grounding

- **Author:** Alibaba Qwen team
- **Source:** https://github.com/QwenLM/Qwen2.5-VL (now redirects to and documents **Qwen3-VL**); Qwen3-VL technical report (2025-11)
- **Type:** Open-weight vision-language model + official README/cookbooks
- **Why it is well regarded:** It is the strongest widely used open-weight VLM family for video. It does timestamp-grounded event localisation and long-video recall, and it runs locally or under vLLM. That makes it the private alternative to Gemini for captioning family footage.

## Model sizes
- Dense: 2B, 4B, 8B, 32B. MoE: 30B-A3B, 235B-A22B. Each comes in Instruct and Thinking variants, plus FP8 builds.
- For a single consumer GPU, the 4B or 8B Instruct models are the practical choice for per-shot captions.

## Passing video (qwen-vl-utils)
```python
# pip install qwen-vl-utils==0.0.14   (README recommends torchcodec backend; decord can hang)
messages = [{"role": "user", "content": [
    {"type": "video", "video": "file:///footage/shot_0042.mp4",
     "max_pixels": 360*420, "fps": 1.0},
    {"type": "text", "text": "Describe the shot in one sentence, then list visible text and whether the camera is shaky."}]}]
text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
images, videos, video_kwargs = process_vision_info(
    messages, image_patch_size=16, return_video_kwargs=True, return_video_metadata=True)
videos, metas = map(list, zip(*videos))
inputs = processor(text=text, images=images, videos=videos, video_metadata=metas,
                   return_tensors="pt", do_resize=False, **video_kwargs).to(model.device)
```
- Video can be a path, a URL or a list of frames. For frame lists, `sample_fps` sets the timestamps.
- Per-video knobs: `fps` (HF default 2), `min_pixels`, `max_pixels`, `total_pixels`. Keep `total_pixels` below `24576*32*32` to bound sequence length.
- The HF processor can take `num_frames=128, fps=None` instead of an fps.

## Serving with vLLM (>= 0.11)
```bash
vllm serve Qwen/Qwen3-VL-8B-Instruct --media-io-kwargs '{"video": {"num_frames": -1}}'
# per request: extra_body={"mm_processor_kwargs": {"fps": 2, "do_sample_frames": True}}
```

## Temporal features
- Text-timestamp alignment and Interleaved-MRoPE give second-level event localisation. The native context is 256K, extendable to 1M with YaRN (factor 2-3).
- In practice: ask "return JSON events with start_sec/end_sec", then snap them to shot boundaries.

## Pipeline advice
- Caption **per shot**, not per hour-long file. Short inputs give sharper captions and cheaper retries.
- Lower `max_pixels` and `fps` for bulk cataloguing, and re-run the shortlisted highlights at higher settings.
- The same model can read signs and captions (video OCR is covered in the Qwen cookbooks). Use it as a second opinion on Tesseract output.

## Limitations
- VRAM-heavy at large sizes. Long videos at high fps blow up token counts.
- Hallucinated details and counts are possible. Keep captions as search aids, not ground truth.
