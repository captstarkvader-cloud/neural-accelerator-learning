# Day 5 · Computer arithmetic

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 4, Convolution and vision. Review earlier gaps before the lab.

## Purpose and hardware interpretation

ViM-Q stores fixed state. RedMulE casts floating operands before FMA.

## Mathematics

Signed Q with F fractional bits decodes integer d as d·2^(−F). Products add fractional widths.

**Worked miniature** — Raw −5 with F=2 means −1.25. At F=1 it is a rounding tie.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Recommended — Parhami, [Computer Arithmetic](https://web.ece.ucsb.edu/~parhami/text_comp_arit.htm), number representations, addition and floating-point rounding. Inspect [HardFloat RTL and test documentation](https://www.jhauser.us/arithmetic/HardFloat.html).

- Core reading, 45 min — [Arithmetic contracts and fixed grids](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html).
- Optional deeper study, up to 40 min — MIT 6.5940 Lecture 6 in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Compare rounding before and after summation. Specify a fixed MAC interface.
- Use the [formats assignment](../../projects/formats/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

Can saturation and cancellation commute? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
