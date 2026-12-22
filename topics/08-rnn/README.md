# Day 8 · Recurrent networks

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 7, Memory and dataflows. Review earlier gaps before the lab.

## Purpose and hardware interpretation

ViM-Q exploits independent state components instead of a dense U.

## Mathematics

hₜ=tanh(Wxₜ+Uhₜ₋₁+b). State links time steps.

**Worked miniature** — With linear activation, unit input and decay 0.5, zero state becomes 1 then 1.5.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Core reading, 45 min — [Recurrent Neural Networks with Hidden States](../../library/rnn.md).
- Optional deeper study, up to 40 min — Stanford CS231n Lecture 10, recurrence in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Unroll three steps and mark the feedback dependency.
- Use the [rnn assignment](../../projects/rnn/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

Can two independent sequences hide feedback latency? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
