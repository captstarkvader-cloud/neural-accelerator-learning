# vim-q architecture laboratory

[Master](../../MASTER.md) · [Paper](https://arxiv.org/pdf/2605.01935) · [Pinned source](https://github.com/shengzhelyu65/ViM-Q-FCCM-2026/tree/e894efaf190ef621eabd078f0364b72a4903eeb6) · [Experiment log template](../../EXPERIMENT_TEMPLATE.md)

## Required source tour · 90 minutes

1. Start with §§V–VII, Figs. 7 and 10. Draw patch embedding, dense projections, both directional scans, skip, gate and output. Mark where reverse order becomes available. Distinguish reverse scanning from gradient propagation.
2. Inspect [dimensions](https://github.com/shengzhelyu65/ViM-Q-FCCM-2026/blob/e894efaf190ef621eabd078f0364b72a4903eeb6/HW/src/common.h#L27-L67) and [decay](https://github.com/shengzhelyu65/ViM-Q-FCCM-2026/blob/e894efaf190ef621eabd078f0364b72a4903eeb6/HW/src/ssm.h#L12-L25). Compare the clipped repeated squaring approximation against exp. Annotate ap_fixed<32,14> and locate all narrowing sites. W4A8 linear operations do not imply 8-bit state.
3. Follow the [update](https://github.com/shengzhelyu65/ViM-Q-FCCM-2026/blob/e894efaf190ef621eabd078f0364b72a4903eeb6/HW/src/ssm.h#L109-L195), [C projection](https://github.com/shengzhelyu65/ViM-Q-FCCM-2026/blob/e894efaf190ef621eabd078f0364b72a4903eeb6/HW/src/ssm.h#L226-L277) and [gate](https://github.com/shengzhelyu65/ViM-Q-FCCM-2026/blob/e894efaf190ef621eabd078f0364b72a4903eeb6/HW/src/ssm.h#L421-L453). Separate A storage, Δ and u delivery, B/C reuse and two-block reduction. Trace channel zero and a later channel.
4. In [generated Verilog](https://github.com/shengzhelyu65/ViM-Q-FCCM-2026/blob/e894efaf190ef621eabd078f0364b72a4903eeb6/HW/SPINAL/src/main/verilog/SSM/all.v#L13523-L13593) map state bank, address and FIFO valid to each enable. Inspect blocking at lines 13839–13868. Explain why a delayed B beat affects retirement.

## Reproduction and exploration · later sessions

Use the [archived data flow](https://github.com/shengzhelyu65/ViM-Q-FCCM-2026/blob/e894efaf190ef621eabd078f0364b72a4903eeb6/HW/1_run_flow.md#L77-L92) after reviewing dependencies. Keep generated RTL fixed. Compare one direction first, then both against the archive reference, logging first mismatch, accepted issues, stalled cycles and output order. The audit expects 197×384×16 state elements per direction, eight lanes, 24 KiB resident state and 151,296 issues. Verify actual sustained issue independently. Table V describes the complete implementation.

Before channel blocking, price a deeper FIFO and ordinary fusion of update and reduction. Count A and B/C reads, gate input moves, output reordering, state RAM allocation and total window ticks. Explain which storage actually shrinks. Pass with a waveform excerpt, matched reference and a case where your proposed change loses.
