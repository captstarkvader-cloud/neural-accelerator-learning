# Assignment · network

[Roadmap](../../MASTER.md)

**Contract** — X, two sets of weights, biases and targets → predictions, squared loss and gradients. Specify shapes, ordering, precision, invalid inputs and rounding before development.

**Verification** — scalar chain, finite differences and optional autograd. Record expected values independently before checking output. Preserve a failing case and seed if discovered.

**Metrics** — saved activations and forward/backward MACs. State units and distinguish estimates from measurements.

**Done when** a reader can reproduce all checks with a documented command, inspect one trace and explain the measured limit. Keep your own RTL under independent/network. No solution supplied.
