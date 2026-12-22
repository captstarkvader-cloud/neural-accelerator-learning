# Assignment · floating

[Roadmap](../../MASTER.md)

**Contract** — FP16 operands and rounding mode → product bits and flags. Specify shapes, ordering, precision, invalid inputs and rounding before development.

**Verification** — zeros, subnormals, halfway, infinity and NaN against independent reference. Record expected values independently before checking output. Preserve a failing case and seed if discovered.

**Metrics** — error in ULPs and normalization steps. State units and distinguish estimates from measurements.

**Done when** a reader can reproduce all checks with a documented command, inspect one trace and explain the measured limit. Keep your own RTL under independent/floating. No solution supplied.
