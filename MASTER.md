# Neural accelerator learning studio

**Start today.** Read [Environment](ENVIRONMENT.md), open Day 1, draw the two input matrices and predict shapes before using Python. Save your first trace in notes/ and update [Progress](PROGRESS.md). A notebook and standard Python suffice.

The primary goal is independent analysis of ViM-Q recurrent storage and operand service. The second is engineering fluency with RedMulE casts, training dependencies and reuse. Assume basic Python loops, algebra, derivatives, binary integers and familiarity with clocks. If needed, spend an extra session on the prerequisite before advancing. No expectation of mastery in fifteen days.

[Reading list](READING_LIST.md) · [Video library](VIDEOS.md) · [Glossary](GLOSSARY.md) · [Research targets](RESEARCH_TARGETS.md) · [Paper notes](PAPER_TEMPLATE.md) · [Experiment record](EXPERIMENT_TEMPLATE.md) · [Source policy](upstream/README.md) · [Inventory](INVENTORY.md)

## Intensive calendar

Plan six to eight hours/day. Core plan: 60 min required reading and lecture, 90 min mathematical derivation, 120 min Python exercise, 60 min hardware analysis, 30 min review and breaks between blocks. This is six hours of study. Use up to two more hours for clearly optional video or deeper chapters. Optional material can move to the advanced track. Do not treat the full linked series or book as a daily prerequisite. Day guides identify the required short sections and practical task. Each day links a guide, primary reading and assignment. Days 5 and 6 also start the [fixed MAC](projects/fixed-mac/README.md) and [floating arithmetic](projects/floating/README.md) specifications.

|Day and guide|Mandatory core reading (45–60 min)|Practice|Outcome to defend|
|---|---|---|---|
|[1. Linear algebra and tensors](topics/01-matmul/README.md)|[Matrix--Matrix Multiplication and Reduction](library/linear-algebra.md)|[matmul](projects/matmul/README.md)|When does transpose require copying?|
|[2. Neural forward propagation](topics/02-network/README.md)|[Hidden Layers and Activation Functions](library/mlp.md)|[network](projects/network/README.md)|Why cannot two layers with ReLU always be collapsed?|
|[3. Backpropagation and autograd](topics/03-network/README.md)|[Computational Graph and Backpropagation](library/backprop.md)|[network](projects/network/README.md)|Which tensors survive the forward pass and why?|
|[4. Convolution and vision](topics/04-conv/README.md)|[Cross-Correlation and Receptive Field](library/conv-layer.md)|[conv](projects/conv/README.md)|How does stride change input service per output?|
|[5. Computer arithmetic](topics/05-formats/README.md)|[Arithmetic contracts and fixed grids](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html)|[formats](projects/formats/README.md)|Can saturation and cancellation commute?|
|[6. Accelerators and systolic arrays](topics/06-array/README.md)|[Gemmini §2 mesh and operand order](https://github.com/ucb-bar/gemmini/tree/master)|[array](projects/array/README.md)|Which pipeline registers must freeze?|
|[7. Memory and dataflows](topics/07-dataflow/README.md)|[Service demands and compact projection](https://www.intel.com/content/www/us/en/docs/programmable/683082/22-1/roofline-performance-model.html)|[dataflow](projects/dataflow/README.md)|How can a queue fill below average capacity?|
|[8. Recurrent networks](topics/08-rnn/README.md)|[Recurrent Neural Networks with Hidden States](library/rnn.md)|[rnn](projects/rnn/README.md)|Can two independent sequences hide feedback latency?|
|[9. Transformers and attention](topics/09-attention/README.md)|[Self-attention and positional encoding](library/self-attention-and-positional-encoding.md)|[attention](projects/attention/README.md)|What grows quadratically with sequence length?|
|[10. Discrete state spaces](topics/10-ssm/README.md)|[§2 state equations and discretization (U)](https://arxiv.org/pdf/2312.00752)|[ssm](projects/ssm/README.md)|Why must the A=0 case be handled?|
|[11. Mamba and selection](topics/11-selective/README.md)|[§3.2–3.3 Algorithms 1 and 2 (U)](https://arxiv.org/pdf/2312.00752)|[selective](projects/selective/README.md)|When is a fixed convolution invalid?|
|[12. Vision Mamba and ViM-Q](topics/12-selective/README.md)|[§3 bidirectional encoder and Fig. 2 (U)](https://arxiv.org/pdf/2401.09417)|[selective](projects/selective/README.md)|Which data must wait for future tokens?|
|[13. ViM-Q source dissection](topics/13-recurrent-rtl/README.md)|[§2 ViM-Q state enables and stream diagram](https://arxiv.org/pdf/2605.01935)|[recurrent-rtl](projects/recurrent-rtl/README.md)|What ensures a read sees the new state?|
|[14. Independent recurrent RTL](topics/14-recurrent-rtl/README.md)|[ViM-Q §§V–VI Figs. 7 and 10 (U)](https://arxiv.org/pdf/2605.01935)|[recurrent-rtl](projects/recurrent-rtl/README.md)|What happens if output stalls during a state write?|
|[15. Design-space exploration](topics/15-dataflow/README.md)|[ViM-Q Table V and design alternatives](https://arxiv.org/pdf/2605.01935)|[dataflow](projects/dataflow/README.md)|Which observation would reverse your ranking?|

## Before the 15 days

If vectors, derivatives or Python are rusty, take one day to review the first five chapters of the [3Blue1Brown linear algebra series](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr), then work through Karpathy’s [micrograd lecture](https://www.youtube.com/watch?v=VMj-3S1tku0) through the first manual backpropagation and optimization steps.

## Dependencies and completion gates

1. Days 1–4 build shapes → forward graph → adjoints → spatial workloads. Pass by tracing one output, one gradient and one border window.
2. Days 5–7 build arithmetic → compute placement → memory limits. Pass with a rounding counterexample, a wavefront and a port budget.
3. Days 8–12 use gradients and memory analysis to contrast recurrent feedback, attention and selective dynamics. Pass by deriving a scalar discretization and tracing both directions through one patch sequence.
4. Days 13–15 connect these models to [ViM-Q](architectures/vim-q/README.md). Pass the intensive stage with an annotated source trace, independent RTL specification, verification plan and controlled comparison. Track working RTL separately.

## Advanced Mamba reading

This is optional after the 15-day core and required before proposing Mamba-specific architectural changes. After Day 11, read Gu and Dao, [Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality](https://arxiv.org/abs/2405.21060), §§2–4 and the SSD algorithm. Compare Mamba-1 selective scan with Mamba-2 head-wise state-space duality, chunking and matrix-shaped computation. Add this after Mamba-1 and before advanced ViM-Q source work. Mamba-2 informs the model evolution; it does not change the ViM-Q implementation under study.

## After Day 15

- Weeks 3–4, 20–30 h — finish fixed MAC, small systolic and recurrent RTL. Require bit comparisons under stalls and a reproducible cycle table.
- Weeks 5–6, 20–30 h — [advanced RedMulE track](architectures/redmule/README.md). Defend cast boundaries and a dependent GEMM traffic ledger before proposing forwarding.
- Weeks 7–9, 30–45 h — reproduce one unmodified ViM-Q direction, reconcile source and measured service and establish an optimized control. Keep setup failures in the experiment log.
- Later, after review — follow [research targets](RESEARCH_TARGETS.md). Require independent verification, held-out workloads and full resource accounting before a publication claim.
