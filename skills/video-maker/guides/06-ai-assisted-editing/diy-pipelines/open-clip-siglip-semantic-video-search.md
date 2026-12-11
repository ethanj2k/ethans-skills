# OpenCLIP / SigLIP embeddings for semantic footage search

- **Authors:** OpenCLIP is by the ML Foundations / LAION team (Ilharco, Wortsman, Cherti et al.). SigLIP and SigLIP 2 are by Google (weights loadable through OpenCLIP).
- **Sources:**
  - https://github.com/mlfoundations/open_clip (README and pretrained-model table)
  - Pattern write-ups, confirmed via search: Antti Havanko, "Creating a semantic video search with OpenAI's Clip" (https://anttihavanko.medium.com/creating-a-semantic-video-search-with-openais-clip-model-13ff14990fbd); Guy Ross, "Using CLIP to Build a Natural Language Video Search Engine" (https://medium.com/@guyallenross/using-clip-to-build-a-natural-language-video-search-engine-6498c03c40d2)
- **Type:** Library and model zoo, plus engineering blog patterns
- **Why it is well regarded:** OpenCLIP is the reference open implementation of CLIP. Its zoo has the strongest open image-text encoders: SigLIP/SigLIP2, DFN, MetaCLIP/PE. Text-to-frame retrieval with these models is the standard way to make "find the clip where we're on the boat at sunset" work locally.

## Picking a model (zero-shot ImageNet-1k, from the README)
| Model (`arch`, `pretrained`) | Acc | Notes |
|---|---|---|
| ViT-B-32-256, DataComp-1B | 72.8% | Fast baseline, fine on CPU |
| ViT-L-14, DataComp-1B | 79.2% | Good quality/speed balance on GPU |
| ViT-SO400M-14-SigLIP-384 (WebLI) | 83.1% | Strong; sigmoid loss |
| ViT-SO400M-16-SigLIP2-384 (WebLI multilingual) | 84.1% | **Good default for mixed-language travel queries** |
| ViT-H-14-378-quickgelu (DFN-5B) | 84.4% | Heavy |
| PE-Core-bigG-14-448 (MetaCLIP-5.4B) | 85.4% | Heaviest |

`open_clip.list_pretrained()` lists the valid (arch, tag) pairs. `-quickgelu` variants must be loaded with the matching config, or accuracy drops.

## Minimal indexing code
```python
import torch, open_clip, numpy as np
from PIL import Image
model, _, preprocess = open_clip.create_model_and_transforms(
    "ViT-L-14", pretrained="datacomp_xl_s13b_b90k")   # check list_pretrained()
model.eval()                                           # models start in train mode
tok = open_clip.get_tokenizer("ViT-L-14")

def embed_images(paths):
    x = torch.stack([preprocess(Image.open(p).convert("RGB")) for p in paths])
    with torch.no_grad():
        f = model.encode_image(x)
    return torch.nn.functional.normalize(f, dim=-1).numpy()

def embed_text(q):
    with torch.no_grad():
        f = model.encode_text(tok([q]))
    return torch.nn.functional.normalize(f, dim=-1).numpy()[0]

# cosine similarity = dot product of L2-normalised vectors
scores = frame_matrix @ embed_text("kids jumping into a swimming pool")
```

## The pattern the blog write-ups converge on
1. **Segment** with PySceneDetect (Ross) or sample a subset of frames (Havanko). Embedding every frame is wasteful.
2. **Sample** a few frames per shot, e.g. 1 fps or 3 per shot.
3. **Embed** them with the image encoder. Ross **averages the embeddings within a scene** to get one vector per shot, which reduces noise and index size. Keep per-frame vectors too if you want sub-shot localisation.
4. **Store** the vectors with (file, shot, t_start, t_end, thumbnail). FAISS, sqlite-vec, Qdrant or plain NumPy all work at home-archive scale. Normalise first and use inner product.
5. **Query**: embed the text and take the top-k by cosine. Re-rank with a VLM caption or transcript match if needed.

## Tips
- Prompt engineering helps: "a photo of ..." style queries often score better on CLIP-family models.
- Combine it with transcripts (Whisper) and OCR text in one hybrid index. CLIP is weak on reading text in frames and on counting.
- Use the same embedding for **near-duplicate detection**: cosine above roughly 0.95 between adjacent shots means a likely duplicate take. Calibrate on your own footage.
- Zero-shot tagging: score each shot against a fixed label list ("beach", "wedding ceremony", "cake cutting", "fireworks"...) and keep labels above a calibrated margin.

## Limitations
- Similarity scores are not calibrated probabilities. Thresholds differ per model.
- It works on single frames, so actions and motion ("someone falls over") are poorly captured. Use VLM captions or video-native models for those.
