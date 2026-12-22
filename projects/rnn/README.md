# Assignment · rnn

[Roadmap](../../MASTER.md)

**Contract** — sequence, h0 and weights → hidden trajectory. Specify shapes, ordering, precision, invalid inputs and rounding before development.

**Verification** — zero input and repeated tokens against manual unroll. Record expected values independently before checking output. Preserve a failing case and seed if discovered.

**Metrics** — state bytes and dependency length. State units and distinguish estimates from measurements.

**Done when** a reader can reproduce all checks with a documented command, inspect one trace and explain the measured limit. Keep your own RTL under independent/rnn. No solution supplied.
