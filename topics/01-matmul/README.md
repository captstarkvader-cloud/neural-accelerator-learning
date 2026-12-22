# Day 1 · Linear algebra and tensors

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Basic algebra and Python. Review earlier gaps before the lab.

## Purpose and hardware interpretation

RedMulE broadcasts operands. Label which index stays fixed at a PE.

## Mathematics

Yᵢⱼ=Σₖ XᵢₖWₖⱼ. M rows, K contracted terms, N columns.

**Worked miniature** — [2,3] dotted with [4,1] gives 11. A 2×3 by 3×4 product owns eight outputs.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Core reading, 45 min — [Matrix--Matrix Multiplication and Reduction](../../library/linear-algebra.md).
- Optional deeper study, up to 40 min — Complete the [3Blue1Brown linear algebra series](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr), focusing first on vectors, linear combinations, transformations and matrix multiplication. Use the [video library](../../VIDEOS.md) for the staged sequence. Relate one diagram to today's equation.
- Trace a 2×3 by 3×2 product and its byte offsets in both storage orders.
- Use the [matmul assignment](../../projects/matmul/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

When does transpose require copying? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
