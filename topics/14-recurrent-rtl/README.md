# Day 14 · Independent recurrent RTL

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 13, ViM-Q source dissection. Review earlier gaps before the lab.

## Purpose and hardware interpretation

Use a smaller independent state engine and compare hazards with ViM-Q.

## Mathematics

Transfer=valid AND ready. State must commit once per accepted update.

**Worked miniature** — Three cycles of valid with ready low then one ready cycle give one transfer.

## Study and practice

- Mandatory, 45 min — [ViM-Q §§V–VI Figs. 7 and 10 (U)](https://arxiv.org/pdf/2605.01935).
- Recommended, up to 40 min — ETH Lecture 22 in the [video index](../../READING_LIST.md#video-index). Relate one diagram to today's equation.
- Specify stalls, reset and read/write collisions before coding. Sketch a testbench.
- Use the [recurrent-rtl assignment](../../projects/recurrent-rtl/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

What happens if output stalls during a state write? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
