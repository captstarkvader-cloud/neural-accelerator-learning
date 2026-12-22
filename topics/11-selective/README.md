# Day 11 · Mamba and selection

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 10, Discrete state spaces. Review earlier gaps before the lab.

## Purpose and hardware interpretation

ViM-Q must deliver dynamic coefficients alongside old state.

## Mathematics

hₜ=aₜ⊙hₜ₋₁+bₜuₜ, yₜ=Cₜhₜ+Duₜ. Δ,B,C can depend on input.

**Worked miniature** — Affine updates (2,1) then (3,4) compose to (6,7). Order matters.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Mandatory video — Umar Jamil, [Mamba and S4 Explained](https://www.youtube.com/watch?v=8Q_tqwpTpVU). Focus on recurrent and convolution forms, scan and selective recurrence. Check derivations against the paper.

- Core reading, 45 min — [§3.2–3.3 Algorithms 1 and 2 (U)](https://arxiv.org/pdf/2312.00752).
- Optional deeper study, up to 40 min — Stanford CS231n Lecture 10, recurrence in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Map one update to streams. Contrast exact discretization with the implemented drive.
- Use the [selective assignment](../../projects/selective/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

When is a fixed convolution invalid? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
