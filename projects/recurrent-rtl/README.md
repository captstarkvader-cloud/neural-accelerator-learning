# Assignment · recurrent-rtl

[Roadmap](../../MASTER.md)

**Contract** — configurable lanes, fixed coefficients per beat, sample, state address and handshake → committed state and projected result. Specify shapes, ordering, precision, invalid inputs and rounding before development.

**Verification** — reset, same-address revisit, random stalls and tail lanes against fixed-point oracle. Record expected values independently before checking output. Preserve a failing case and seed if discovered.

**Metrics** — accepted updates per tick, state traffic and FIFO occupancy. State units and distinguish estimates from measurements.

**Done when** a reader can reproduce all checks with a documented command, inspect one trace and explain the measured limit. Keep your own RTL under independent/recurrent-rtl. No solution supplied.
