# Assignment · attention

[Roadmap](../../MASTER.md)

**Contract** — Q,K,V and mask → probabilities and output. Specify shapes, ordering, precision, invalid inputs and rounding before development.

**Verification** — equal scores, causal isolation and large logits against stable scalar softmax. Record expected values independently before checking output. Preserve a failing case and seed if discovered.

**Metrics** — score bytes and MACs. State units and distinguish estimates from measurements.

**Done when** a reader can reproduce all checks with a documented command, inspect one trace and explain the measured limit. Keep your own RTL under independent/attention. No solution supplied.
