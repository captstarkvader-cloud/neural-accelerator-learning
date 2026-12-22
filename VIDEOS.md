# Video library

Topic-organized video starting points. Use captions where available and pause to redraw the equations. Links point to YouTube or official course pages. Times are suggested study allocations, not video lengths.

## Linear algebra · 2–3 hours

- **Recommended deeper study**, 3Blue1Brown, [Essence of Linear Algebra playlist](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr). The full series is optional across Days 1–2 or later. For the daily core, select the videos on vectors, linear combinations, transformations and matrix multiplication. Revisit determinants, eigenvectors and abstract spaces when useful.
- **Practice**, MIT OCW [18.06 Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/). Lectures 1–3 and 8–10 for systems, elimination and subspaces.

## Neural networks and training · 2.5 hours

- **Mandatory**, Andrej Karpathy, [micrograd lecture](https://www.youtube.com/watch?v=VMj-3S1tku0), 2:25. Watch expression graphs, local derivatives, backward propagation and one optimization step. Source notebooks at [Zero to Hero](https://github.com/karpathy/nn-zero-to-hero).
- **Follow-up**, [Neural Networks: Zero to Hero](https://github.com/karpathy/nn-zero-to-hero), selected lectures 2–4 on MLP training, activations and normalization.

## CNNs and vision · 45–75 minutes

- Stanford CS231n [Lecture 5](https://www.youtube.com/watch?v=bNb2fEVKeEo), convolutional networks. Focus on receptive field, sharing and output shapes.
- [Lecture notes](https://cs231n.github.io/convolutional-networks/) for filter dimensions, padding and stride.

## Accelerator architecture · deeper study, 3–5 hours

- **Mandatory survey**, Vivienne Sze, Yu-Hsin Chen, Tien-Ju Yang and Joel Emer, [Efficient Processing of Deep Neural Networks: A Tutorial and Survey](https://arxiv.org/abs/1703.09039). Read Sections II–IV for data reuse, dataflows, architectures and evaluation metrics. Then skim Section V for model-hardware co-design.
- **Lectures**, MIT [6.5930/1 Hardware Architecture for Deep Learning](https://csg.csail.mit.edu/6.5930/). Select Lecture 2 (DNN components and design method), lectures on energy and dataflow, and the systolic/tensor accelerator lectures. Course page includes current slides and recordings where posted.
- **Video**, Vivienne Sze, [Efficient Computing for Deep Learning, Robotics, and AI](https://www.youtube.com/watch?v=WbLQqPw_n88). Prioritize 20:28 on hardware acceleration.
- **Evaluation**, [How to Evaluate Efficient Deep Neural Network Approaches](https://www.youtube.com/watch?v=HTu7RokJsxc), Vivienne Sze. Pair with the course's metrics lecture.
- **Recommended**, ISCA [Timeloop/Accelergy tutorial](https://www.youtube.com/watch?v=dchmgjmt5Yk), mapping and energy-model concepts.


## Accelerator architecture · continued

- ETH Zürich, [Lecture 27: Systolic Arrays](https://www.youtube.com/watch?v=8zbh4gWGa7I). Focus on wavefront timing, operand skew and PE reuse.

## Computer arithmetic · deeper study, 3–5 hours

- **Book**, Behrooz Parhami, *Computer Arithmetic: Algorithms and Hardware Designs*, 2nd ed. Study chapters on number representations, addition, multiplication, division, floating-point arithmetic and rounding. [Author's book page](https://web.ece.ucsb.edu/~parhami/text_comp_arit.htm). Library purchase or institutional access may be needed.
- **Accessible paper**, David Goldberg, [What Every Computer Scientist Should Know About Floating-Point Arithmetic](https://doi.org/10.1145/103162.103163), focus on rounding, cancellation, guard digits and IEEE operations.
- **RTL references**, [Berkeley HardFloat](https://www.jhauser.us/arithmetic/HardFloat.html) modules and verification guide. Inspect recoding, add/multiply/FMA and rounding. Use as an oracle/design reference, not an unexamined implementation dependency.
- **Optional**, [FloPoCo](https://www.flopoco.org/) arithmetic generator and documentation. Generated RTL license and target assumptions vary by use.

## Recurrent networks and attention · 1–2 hours

- Stanford CS231n [Lecture 10, recurrent networks](https://www.youtube.com/watch?v=6niqTuYFZLQ).
- [Attention explanation](https://www.youtube.com/watch?v=eMlx5fFNoYc), then the local attention chapter.

## State-space models and Mamba · deeper study, 4–6 hours · primary track

1. **Intuition first**, Maarten Grootendorst, [A Visual Guide to Mamba and State Space Models](https://www.maartengrootendorst.com/blog/mamba/). Read the sequence-model and state-space diagrams before equations.
2. **Intuition and math**, Umar Jamil, [Mamba and S4 Explained](https://www.youtube.com/watch?v=8Q_tqwpTpVU). It introduces differential equations, recurrent/convolution views, HiPPO, parallel scan and kernel fusion. Watch through recurrence derivation, then selective scan and memory hierarchy.
3. **Code walkthrough**, [The Annotated S4](https://srush.github.io/annotated-s4/) and its [S4D follow-up](https://srush.github.io/annotated-s4/s4d.html). Implement the scalar recurrence on paper before studying structured parameterization.
4. **Primary paper**, Gu and Dao, [Mamba](https://arxiv.org/abs/2312.00752), Sections 2–3, especially selective SSM equations, scan and hardware-aware algorithm.
5. **Advanced after Mamba-1**, Gu and Dao, [Transformers are SSMs: Structured State Space Duality](https://arxiv.org/abs/2405.21060), §§2–4 and SSD algorithm. Compare selective scan, head-wise duality, chunking and matrix-shaped computation. This belongs to advanced study, not the 15-day core.
6. **Vision**, [Vision Mamba](https://arxiv.org/abs/2401.09417), Section 3, Fig. 2. Then ViM-Q, [paper and implementation links](architectures/vim-q/README.md).

## Matrix and training architecture · 90 minutes

- **Optional deeper study** — ETH [Lecture 27](https://www.youtube.com/watch?v=8zbh4gWGa7I), then RedMulE's [paper and source guide](architectures/redmule/README.md). Draw all four buffers and trace one forward and one gradient GEMM.

## Accessibility and sequence

Short allocation: watch one selected segment and sketch its key picture. Full allocation: take notes and reproduce an equation. If a video link changes, search by exact title and creator, then submit a link correction. Videos provide intuition. The cited paper or official implementation defines technical details.
