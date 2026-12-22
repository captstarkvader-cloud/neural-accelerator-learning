# Assignment · selective

[Roadmap](../../MASTER.md)

**Contract** — sample vectors, per-step Δ,B,C and fixed A → state and projected output. Specify shapes, ordering, precision, invalid inputs and rounding before development.

**Verification** — constant coefficients, reverse ordering and single impulses against serial recurrence. Record expected values independently before checking output. Preserve a failing case and seed if discovered.

**Metrics** — bytes per update and coefficient reuse. State units and distinguish estimates from measurements.

**Done when** a reader can reproduce all checks with a documented command, inspect one trace and explain the measured limit. Keep your own RTL under independent/selective. No solution supplied.
