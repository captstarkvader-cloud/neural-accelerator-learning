# Prioritized reading list

Mandatory core selections are listed in day order. Each is a 45–60 minute assignment. Optional deeper study is marked recommended or optional and should not be added to the daily core unless time remains. Local extracts were checked. Primary and official sources are preferred.

1. [Matrix--Matrix Multiplication and Reduction](library/linear-algebra.md) · 45 min · Linear algebra and tensors. Before reading, watch the complete [3Blue1Brown Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr) series over Days 1–2.
2. [Hidden Layers and Activation Functions](library/mlp.md) · 45 min · Neural forward propagation. Pair with Karpathy’s [micrograd lecture](https://www.youtube.com/watch?v=VMj-3S1tku0), especially neuron, graph backward and optimization sections.
3. [Computational Graph and Backpropagation](library/backprop.md) · 45 min · Backpropagation and autograd
4. [Cross-Correlation and Receptive Field](library/conv-layer.md) · 45 min · Convolution and vision
5. [Arithmetic contracts and fixed grids](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) · 45 min · Computer arithmetic
6. [Efficient Processing of Deep Neural Networks survey](https://arxiv.org/abs/1703.09039) · 60 min · Accelerators and systolic arrays. Read §§II–IV, then inspect [Gemmini](https://github.com/ucb-bar/gemmini) as an open accelerator example.
7. [Service demands and compact projection](https://www.intel.com/content/www/us/en/docs/programmable/683082/22-1/roofline-performance-model.html) · 45 min · Memory and dataflows
8. [Recurrent Neural Networks with Hidden States](library/rnn.md) · 45 min · Recurrent networks
9. [Self-attention and positional encoding](library/self-attention-and-positional-encoding.md) · 45 min · Transformers and attention
10. [Intuitive state-space primer](https://www.maartengrootendorst.com/blog/mamba/) followed by [The Annotated S4](https://srush.github.io/annotated-s4/) · 60 min · Discrete state spaces. Derive a scalar recurrence before Mamba.
11. [Umar Jamil, Mamba and S4 Explained](https://www.youtube.com/watch?v=8Q_tqwpTpVU), then Mamba paper §§2–3 · 90 min · Mamba and selection.
12. [§3 bidirectional encoder and Fig. 2 (U)](https://arxiv.org/pdf/2401.09417) · 45 min · Vision Mamba and ViM-Q
13. [§2 ViM-Q state enables and stream diagram](https://arxiv.org/pdf/2605.01935) · 45 min · ViM-Q source dissection
14. [ViM-Q §§V–VI Figs. 7 and 10 (U)](https://arxiv.org/pdf/2605.01935) · 45 min · Independent recurrent RTL
15. [ViM-Q Table V and design alternatives](https://arxiv.org/pdf/2605.01935) · 45 min · Design-space exploration

## Video library

Use the [topic-organized video library](VIDEOS.md). It includes complete linear algebra and micrograd recommendations, accelerator tutorials, arithmetic RTL references, and the SSM and Mamba sequence. Direct video links were checked during this update.

## Mamba evolution

- Advanced mandatory, 60–90 min after Mamba-1 — Gu and Dao, [Transformers are SSMs](https://arxiv.org/abs/2405.21060), §§2–4 and SSD algorithm. Contrast selective scan and head-wise chunked state-space duality. Also listed in the [video and advanced study guide](VIDEOS.md).

## Foundational architecture papers

- Mandatory, 60 min — [Eyeriss](https://ieeexplore.ieee.org/document/7738524), §III and Figs. 5–8. Reuse and row-stationary dataflow.
- Mandatory, 60 min — [MAESTRO](https://arxiv.org/abs/1805.02566), mapping and cost model sections. Compare data reuse with layer dimensions.
- Recommended, 45 min — [Timeloop](https://arxiv.org/abs/2009.11206), architecture and mapping formulation.
- Recommended, 45 min — [FlashAttention](https://arxiv.org/abs/2205.14135), §§2–3 and IO complexity. Connect tiling to memory traffic.
- Recommended, 60 min — [Mamba](https://arxiv.org/abs/2312.00752), §§2–3; [ViM](https://arxiv.org/abs/2401.09417), §3/Fig. 2; [ViM-Q](https://arxiv.org/abs/2605.01935), hardware architecture and evaluation sections.
- Recommended, 60 min — [RedMulE](https://arxiv.org/abs/2301.03904), Figs. 5–6, 12 and implementation sections.

## Extensions

- Recommended, 25 min — [PyTorch autograd basics](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) U, computational graph and gradients.
- Recommended, 30 min — [Stanford CS231n lecture notes](https://cs231n.github.io/convolutional-networks/) U, spatial arrangement and parameter sharing.
- Optional, 45 min — [MIT 18.06 Lecture 1](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-1-the-geometry-of-linear-equations/) U, row and column pictures.
- Recommended, 45 min — [Parhami computer arithmetic](https://web.ece.ucsb.edu/~parhami/text_comp_arit.htm), chapters on representations, addition, multiplication and floating point. See [HardFloat](https://www.jhauser.us/arithmetic/HardFloat.html) and its test guide for floating-point RTL. [RedMulE](https://arxiv.org/abs/2301.03904), Figs. 5–6 and 12, casts versus compute.
- Optional, 30 min — [OCP microscaling format specification](https://opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf), format tables and conversion rules.
- Advanced mandatory, 90 min each — [ViM-Q source tour](architectures/vim-q/README.md) and [RedMulE source tour](architectures/redmule/README.md).
