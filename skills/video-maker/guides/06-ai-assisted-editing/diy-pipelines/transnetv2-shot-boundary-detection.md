# TransNet V2: neural shot-transition detection

- **Authors:** Tomáš Souček, Jakub Lokoč (Charles University)
- **Source:** https://github.com/soCzech/TransNetV2 ; paper arXiv:2008.04838 ("TransNet V2: An effective deep network architecture for fast shot transition detection", 2020)
- **Type:** Research paper + MIT-licensed code with pretrained weights (TensorFlow and PyTorch inference)
- **Why it is well regarded:** It was state of the art on standard shot-boundary benchmarks when published. It catches **gradual transitions** (dissolves, fades, wipes) that histogram or content-difference methods miss. It is widely used as the shot splitter in video-retrieval research.

## Reported F1 (authors' re-evaluation)
| Model | ClipShots | BBC Planet Earth | RAI |
|---|---|---|---|
| TransNet V2 | **77.9** | **96.2** | 93.9 |
| TransNet (v1) | 73.5 | 92.9 | **94.3** |
| Hassanien et al. | 75.9 | 92.6 | 93.9 |
| Tang et al. (ResNet) | 76.1 | 89.3 | 92.8 |

## Method (from the paper and repo)
- A 3D-CNN over short stacks of heavily downscaled frames predicts a per-frame "transition" probability. Hard cuts and gradual transitions are handled by separate prediction heads.
- The authors note you do **not** need to train it, because pretrained weights are provided. The training data (ClipShots, BBC Planet Earth, RAI, optional IACC.3) runs to tens or hundreds of GB.
- Inference lives in `inference/` (TensorFlow) and `inference-pytorch/`. Each folder has its own README with the run command. You pass a video file; it decodes frames with ffmpeg and writes per-frame predictions plus a scenes list.

## Use in a DIY pipeline
- Run it **instead of** PySceneDetect on edited material (old wedding DVDs, already-edited family films, broadcast recordings) where dissolves are common.
- On raw single-take camera clips it adds little. Cuts are camera start/stop events you already know from the file boundaries.
- Thresholding: the code picks transitions from per-frame probabilities. If you tune it, look at the raw probability curve the same way you would with PySceneDetect `--stats`.

## Limitations
- It needs TensorFlow or PyTorch, so it is heavier than PySceneDetect. A GPU is helpful for long archives.
- It is trained on broadcast and film content, so very dark, underwater or heavily stylised footage can confuse it.
- Exact inference CLI flags are in the sub-READMEs, not the main README. Check them when installing.
