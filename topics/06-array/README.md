# Day 6 · Accelerators and systolic arrays

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 5, Computer arithmetic. Review earlier gaps before the lab.

## Purpose and hardware interpretation

Compare neighbor forwarding with RedMulE row broadcasts.

## Mathematics

An ideal R×C mesh peaks at RC MACs/tick. Diagonal wavefront delay is i+j.

**Worked miniature** — On a 2×2 mesh the last PE sees the first pair two advances after the first PE.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Mandatory supplement — Sze et al., [DNN processing tutorial and survey](https://arxiv.org/abs/1703.09039), §§II–IV.
- Recommended — MIT [6.5930/1](https://csg.csail.mit.edu/6.5930/) lectures on architecture, memory/dataflow and accelerators.

- Core reading, 45 min — [Gemmini §2 mesh and operand order](https://github.com/ucb-bar/gemmini/tree/master).
- Optional deeper study, up to 40 min — ETH Lecture 27 in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Draw a 3×2 wavefront with one global hold.
- Use the [array assignment](../../projects/array/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

Which pipeline registers must freeze? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
