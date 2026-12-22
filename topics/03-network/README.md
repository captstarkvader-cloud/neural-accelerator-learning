# Day 3 · Backpropagation and autograd

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 2, Neural forward propagation. Review earlier gaps before the lab.

## Purpose and hardware interpretation

RedMulE must deliver X again for dW. Autograd saves or recomputes it.

## Mathematics

For Y=XW and E=∂L/∂Y, dX=EWᵀ and dW=XᵀE.

**Worked miniature** — For y=3x and L=y²/2 at x=2, the gradient is 18.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Mandatory video — Karpathy’s [micrograd lecture](https://www.youtube.com/watch?v=VMj-3S1tku0), graph backward and manual optimization sections.

- Core reading, 45 min — [Computational Graph and Backpropagation](../../library/backprop.md).
- Optional deeper study, up to 40 min — 3Blue1Brown backpropagation calculus, Ch. 4 in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Sketch a reverse tape and compare one gradient with a centered finite difference away from a kink.
- Use the [network assignment](../../projects/network/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

Which tensors survive the forward pass and why? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
