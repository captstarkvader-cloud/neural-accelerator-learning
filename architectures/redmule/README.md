# redmule architecture laboratory

[Master](../../MASTER.md) · [Paper](https://arxiv.org/pdf/2301.03904) · [Pinned source](https://github.com/pulp-platform/redmule/tree/51cd0647fac7d2ccf6aea955255a0021bfb1b056) · [Experiment log template](../../EXPERIMENT_TEMPLATE.md)

## Required source tour · 90 minutes

1. Study Figs. 5–6 and §5.4. Draw 12 rows of four compute elements. Follow the [row](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/rtl/redmule_row.sv#L65-L130) and [feedback](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/rtl/redmule_engine.sv#L117-L128). Locate a live sum between launches.
2. Inspect [X](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/rtl/x_buffer/redmule_x_buffer.sv#L110-L120), [W](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/rtl/w_buffer/redmule_w_buffer.sv#L13-L59) and [Y/Z](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/rtl/z_buffer/redmule_z_buffer_scm.sv#L23-L34). Explain X retention, W movement, Y seed and Z drain through orthogonal access. Compare the 288-bit HCI connection with 256 useful bits.
3. Follow [cast-in](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/rtl/redmule_castin.sv#L34-L91) and [cast-out](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/rtl/redmule_castout.sv#L34-L89). Mark FP8 storage, FP16 arithmetic and RNE. Review Fig. 12 before attributing area to conversion.

## Advanced milestones · 20–30 hours

- 5 h — derive Z=XA, ZB, dB=ZᵀE, dZ=EBᵀ and dA=XᵀdZ. Use 64 tokens, width 128 and rank four. Mark last use and predict traffic. The linked FP32 graph is a shape witness only.
- 6–10 h — review [testbench instructions](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/README.md) and [scheduler](https://github.com/pulp-platform/redmule/blob/51cd0647fac7d2ccf6aea955255a0021bfb1b056/rtl/redmule_scheduler.sv#L568-L572). After setup review, reproduce one unmodified supported regression, then tails and memory stalls. Record numerical oracle, accepted loads and enabled FMA cycles.
- 5 h — compare prepacked weights and producer-selected layouts with explicit transpose. Use public Gemmini documentation to compare operand order. Check whether an actual copy survives.
- 4–10 h — assess a rounded 12×4 strip forwarded into X. Preserve backward access and price prefetch conflicts. Pass with a bit-level cast trace and complete cycle and byte ledger across dependent jobs.
