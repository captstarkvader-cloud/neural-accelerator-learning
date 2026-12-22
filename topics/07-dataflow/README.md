# Day 7 · Memory and dataflows

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 6, Accelerators and systolic arrays. Review earlier gaps before the lab.

## Purpose and hardware interpretation

Both targets share resources. Sum demands on one port before taking maxima.

## Mathematics

Intensity I=MACs/byte. Throughput ≤ min(peak, bandwidth·I).

**Worked miniature** — 4 B/tick at 3 MAC/B caps throughput at 12 MAC/tick.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Core reading, 45 min — [Service demands and compact projection](https://www.intel.com/content/www/us/en/docs/programmable/683082/22-1/roofline-performance-model.html).
- Optional deeper study, up to 40 min — ETH Lecture 22 in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Compare output-stationary and weight-stationary schedules with a short tail.
- Use the [dataflow assignment](../../projects/dataflow/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

How can a queue fill below average capacity? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
