# Day 12 · Vision Mamba and ViM-Q

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 11, Mamba and selection. Review earlier gaps before the lab.

## Purpose and hardware interpretation

ViM-Q aligns two scan directions before downstream processing.

## Mathematics

For nonoverlapping P×P patches the count is HW/P² before special tokens.

**Worked miniature** — 224² with P=16 gives 196 patches. One class token gives 197.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Core reading, 45 min — [§3 bidirectional encoder and Fig. 2 (U)](https://arxiv.org/pdf/2401.09417).
- Optional deeper study, up to 40 min — Stanford CS231n Lecture 10, recurrence in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Draw both passes including reversed indices and output alignment.
- Use the [selective assignment](../../projects/selective/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

Which data must wait for future tokens? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
