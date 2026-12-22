# Day 9 · Transformers and attention

[Master](../../MASTER.md) · [Progress](../../PROGRESS.md)

**Prerequisite** — Day 8, Recurrent networks. Review earlier gaps before the lab.

## Purpose and hardware interpretation

Contrast score storage with ViM-Q state and map both GEMMs to RedMulE.

## Mathematics

Attention=softmax(QKᵀ/√d)V over keys of width d.

**Worked miniature** — Equal logits on two values 2 and 6 yield 4.

## Study and practice

- Mandatory, 45 min — [Self-attention and positional encoding](../../library/self-attention-and-positional-encoding.md).
- Recommended, up to 40 min — 3Blue1Brown attention, Ch. 6 in the [video index](../../READING_LIST.md#video-index). Relate one diagram to today's equation.
- Trace a masked three-token head. Identify which layouts change.
- Use the [attention assignment](../../projects/attention/README.md) for the engineering session. Start with a tiny input and a prediction. Record any unfinished implementation separately.

## Exit check

What grows quadratically with sequence length? Which operand would you retain if storage halved?

Finish when you can reproduce the example from memory, explain your trace and defend your answer with units or tensor indices.

## Learner notes

Prediction —

Trace and discrepancy —

Question for tomorrow —
