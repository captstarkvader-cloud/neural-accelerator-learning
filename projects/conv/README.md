# Assignment · conv

[Roadmap](../../MASTER.md)

**Contract** — HWC image, filters, stride and padding → feature map. Specify shapes, ordering, precision, invalid inputs and rounding before development.

**Verification** — impulse, borders and stride against explicit windows. Record expected values independently before checking output. Preserve a failing case and seed if discovered.

**Metrics** — line bytes and MACs. State units and distinguish estimates from measurements.

**Done when** a reader can reproduce all checks with a documented command, inspect one trace and explain the measured limit. Keep your own RTL under independent/conv. No solution supplied.
