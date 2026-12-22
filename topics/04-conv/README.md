# Day 4 · Convolution and vision

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 3, Backpropagation and autograd. Review earlier gaps before the lab.

## Purpose and hardware interpretation

ViM-Q patch formation also converts spatial neighborhoods into vectors.

## Mathematics

Output width floor((W+2P−K)/S)+1 for unit dilation.

**Worked miniature** — A width 7 input with kernel 3, stride 2 and no padding yields 3 positions.

## Study and practice

- Mandatory, 45 min — [Cross-Correlation and Receptive Field](../../library/conv-layer.md).
- Recommended, up to 40 min — Stanford CS231n Lecture 5, convolution in the [video index](../../READING_LIST.md#video-index). Relate one diagram to today's equation.
- Trace overlapping windows and identify reusable lines.
- Use the [conv assignment](../../projects/conv/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

How does stride change input service per output? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
