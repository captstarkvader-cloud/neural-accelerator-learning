# Prioritized reading list

Mandatory in day order. Times are study allocations. Local extracts downloaded and checked. Research links are prior audit references. External links marked U were not rechecked in setup.

1. [Matrix--Matrix Multiplication and Reduction](library/linear-algebra.md) · 45 min · Linear algebra and tensors
2. [Hidden Layers and Activation Functions](library/mlp.md) · 45 min · Neural forward propagation
3. [Computational Graph and Backpropagation](library/backprop.md) · 45 min · Backpropagation and autograd
4. [Cross-Correlation and Receptive Field](library/conv-layer.md) · 45 min · Convolution and vision
5. [Arithmetic contracts and fixed grids](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) · 45 min · Computer arithmetic
6. [Gemmini §2 mesh and operand order](https://github.com/ucb-bar/gemmini/tree/master) · 45 min · Accelerators and systolic arrays
7. [Service demands and compact projection](https://www.intel.com/content/www/us/en/docs/programmable/683082/22-1/roofline-performance-model.html) · 45 min · Memory and dataflows
8. [Recurrent Neural Networks with Hidden States](library/rnn.md) · 45 min · Recurrent networks
9. [Self-attention and positional encoding](library/self-attention-and-positional-encoding.md) · 45 min · Transformers and attention
10. [§2 state equations and discretization (U)](https://arxiv.org/pdf/2312.00752) · 45 min · Discrete state spaces
11. [§3.2–3.3 Algorithms 1 and 2 (U)](https://arxiv.org/pdf/2312.00752) · 45 min · Mamba and selection
12. [§3 bidirectional encoder and Fig. 2 (U)](https://arxiv.org/pdf/2401.09417) · 45 min · Vision Mamba and ViM-Q
13. [§2 ViM-Q state enables and stream diagram](https://arxiv.org/pdf/2605.01935) · 45 min · ViM-Q source dissection
14. [ViM-Q §§V–VI Figs. 7 and 10 (U)](https://arxiv.org/pdf/2605.01935) · 45 min · Independent recurrent RTL
15. [ViM-Q Table V and design alternatives](https://arxiv.org/pdf/2605.01935) · 45 min · Design-space exploration

## Video index

Recommended. Study up to 40 min each, revisiting relevant diagrams on repeat days. ETH and MIT metadata checked in the earlier workspace. Others U. No videos downloaded.

- [3Blue1Brown linear algebra Ch. 3](https://www.youtube.com/watch?v=kYB8IZa5AuE) · U · matrix columns as transformed axes
- [Neural networks Ch. 1](https://www.youtube.com/watch?v=aircAruvnKk) · U · activations
- [Backpropagation calculus Ch. 4](https://www.youtube.com/watch?v=tIeHLnjs5U8) · U · local derivatives
- [Stanford CS231n Lecture 5](https://www.youtube.com/watch?v=bNb2fEVKeEo) · U · filter dimensions
- [MIT 6.5940 Lecture 6](https://www.youtube.com/watch?v=g-TzDApaE88) · quantization
- [ETH Lecture 27](https://www.youtube.com/watch?v=8zbh4gWGa7I) · systolic movement
- [ETH Lecture 22](https://www.youtube.com/watch?v=N8lq1UCNYSs) · memory ports and hierarchy
- [Stanford CS231n Lecture 10](https://www.youtube.com/watch?v=6niqTuYFZLQ) · U · unrolling and recurrence
- [Attention Ch. 6](https://www.youtube.com/watch?v=eMlx5fFNoYc) · U · queries and keys

## Extensions

- Recommended, 25 min — [PyTorch autograd basics](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) U, computational graph and gradients.
- Recommended, 30 min — [Stanford CS231n lecture notes](https://cs231n.github.io/convolutional-networks/) U, spatial arrangement and parameter sharing.
- Optional, 45 min — [MIT 18.06 Lecture 1](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-1-the-geometry-of-linear-equations/) U, row and column pictures.
- Recommended, 30 min each — [architecture notebook guide](https://arxiv.org/pdf/2301.03904), B and C exercises. [RedMulE paper](https://arxiv.org/pdf/2301.03904), Figs. 5–6 and 12, casts versus compute.
- Optional, 40 min — [block-scale handoff](https://opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf), sections 1–2 for numerical contract contrasts.
- Advanced mandatory, 90 min each — [ViM-Q source tour](architectures/vim-q/README.md) and [RedMulE source tour](architectures/redmule/README.md). Revisions from the prior audits.
