# Day 15 · Design-space exploration

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 14, Independent recurrent RTL. Review earlier gaps before the lab.

## Purpose and hardware interpretation

Compare channel blocking against tuned ViM-Q and transfer the method to RedMulE.

## Mathematics

T≥max(compute time, independent port times). Include startup and drain separately.

**Worked miniature** — 100 compute ticks and 70 read ticks cost at least 100 overlapped or 170 serialized.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Core reading, 45 min — [ViM-Q Table V and design alternatives](https://arxiv.org/pdf/2605.01935).
- Optional deeper study, up to 40 min — ETH Lecture 22 in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Plan a sweep over channels, lanes and FIFO depth. Price coefficient replay.
- Use the [dataflow assignment](../../projects/dataflow/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

Which observation would reverse your ranking? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
