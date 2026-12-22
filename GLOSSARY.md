# Working notation

- Tensor — indexed array. Shape gives extents. Stride gives address increment per index.
- GEMM — matrix multiply with optional scaled addition. M and N are output extents, K the contracted dimension.
- Adjoint — reverse sensitivity of loss to a value. Autograd accumulates these along graph edges.
- Activation — intermediate layer value. Receptive field — input region affecting an output.
- Attention — query-dependent weighted sum of values using key similarities.
- SSM — state-space model. A describes dynamics, B input drive, C readout, D direct path, Δ step size. In hardware tables D may instead denote channel count.
- Selectivity — input-dependent dynamics or readout. Scan — ordered prefix composition of updates.
- MAC — multiply and accumulate. FMA rounds a fused product plus add once.
- FP8 / FP16 — floating encodings. Always specify exponent, fraction and exceptional values. ULP is one last-place step. RNE selects the even significand at a midpoint.
- Fixed point — integer times a fixed power of two. Saturation clamps, wrap discards high bits.
- PE — processing element. Stationary data stays local across reuse. Broadcast supplies multiple consumers.
- Bank — independently addressed memory partition. FIFO preserves order. Backpressure delays acceptance.
- II — initiation interval between launches. Latency measures input to result. Throughput counts completed work per time.
- HLS — high-level synthesis. RTL — register transfer level. A synthesis estimate differs from routed timing and board measurement.
