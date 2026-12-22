# Day 2 · Neural forward propagation

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 1, Linear algebra and tensors. Review earlier gaps before the lab.

## Purpose and hardware interpretation

Separate dense work from bias and nonlinear service in RedMulE.

## Mathematics

H=ReLU(XW+b). Broadcast b over rows.

**Worked miniature** — A preactivation of −2 becomes zero, while 3 passes unchanged.

## Study and practice

- Mandatory, 45 min — [Hidden Layers and Activation Functions](../../library/mlp.md).
- Recommended, up to 40 min — 3Blue1Brown neural networks, Ch. 1 in the [video index](../../READING_LIST.md#video-index). Relate one diagram to today's equation.
- Draw the lifetime of each value through two affine layers.
- Use the [network assignment](../../projects/network/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

Why cannot two layers with ReLU always be collapsed? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
