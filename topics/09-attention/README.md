# Day 9 · Transformers and attention

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 8, Recurrent networks. Review earlier gaps before the lab.

## Purpose and hardware interpretation

Contrast score storage with ViM-Q state and map both GEMMs to RedMulE.

## Mathematics

Attention=softmax(QKᵀ/√d)V over keys of width d.

**Worked miniature** — Equal logits on two values 2 and 6 yield 4.

## Study and practice

Use the [six-hour daily core](../../MASTER.md#15-day-intensive-calendar-6-8-hours-daily) for theory, derivation, Python, hardware analysis and review. Optional resources below extend the day by up to two hours and may be deferred.

- Core reading, 45 min — [Self-attention and positional encoding](../../library/self-attention-and-positional-encoding.md).
- Optional deeper study, up to 40 min — 3Blue1Brown attention, Ch. 6 in the [video index](../../VIDEOS.md). Relate one diagram to today's equation.
- Trace a masked three-token head. Identify which layouts change.
- Use the [attention assignment](../../projects/attention/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

What grows quadratically with sequence length? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
