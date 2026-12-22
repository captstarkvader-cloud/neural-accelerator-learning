# Day 10 · Discrete state spaces

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 9, Transformers and attention. Review earlier gaps before the lab.

## Purpose and hardware interpretation

Separate coefficient preparation from state updates in ViM-Q.

## Mathematics

dh/dt=Ah+Bu. Under held input, a=exp(AΔ), b=B(exp(AΔ)−1)/A for scalar nonzero A. h'=ah+bu.

**Worked miniature** — For A=0 the limit is b=BΔ. B=2, Δ=0.5 gives b=1.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Start with [A Visual Guide to Mamba and State Space Models](https://www.maartengrootendorst.com/blog/mamba/) and [The Annotated S4](https://srush.github.io/annotated-s4/). Treat the visual guide as intuition, then derive the equations here.

- Core reading, 45 min — [§2 state equations and discretization (U)](https://arxiv.org/pdf/2312.00752).
- Optional deeper study, up to 40 min — Stanford CS231n Lecture 10, recurrence in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Discretize a stable scalar decay and compare two step sizes.
- Use the [ssm assignment](../../projects/ssm/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

Why must the A=0 case be handled? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
