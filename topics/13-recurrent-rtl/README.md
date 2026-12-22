# Day 13 · ViM-Q source dissection

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 12, Vision Mamba and ViM-Q. Review earlier gaps before the lab.

## Purpose and hardware interpretation

ViM-Q separates state update from C reduction. Distinguish accepted steps and cycles.

## Mathematics

With D channels and N states, resident bits=D·N·state width.

**Worked miniature** — Eight 32-bit state reads provide 256 bits per accepted issue.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Core reading, 45 min — [§2 ViM-Q state enables and stream diagram](https://arxiv.org/pdf/2605.01935).
- Optional deeper study, up to 40 min — ETH Lecture 22 in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Trace one address through enables 2,32,33,40 and inject a missing B beat on paper.
- Use the [recurrent-rtl assignment](../../projects/recurrent-rtl/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

What ensures a read sees the new state? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
