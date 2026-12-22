# Local setup · Ubuntu 26.04.1 · 21 Dec 2026

From a fresh Bash session run

    cd /workspace/neural-accelerator-learning
    bash setup.sh
    source /workspace/workstation/env.sh
    source .venv/bin/activate
    python -V

The default [setup](setup.sh) creates only an isolated Python 3.14.4 environment via local uv 0.13.17. Day 1 uses lists, paper and pencil. No pip bootstrap required. Optional later command `bash setup.sh --deps` requests binary wheels for [these pins](requirements.txt) in the venv. Network resolution and compatibility untested. No OS changes. If the workstation helper returns early with tools missing, start a fresh shell without /workspace/.bin already in PATH.

| Inspected tool | Version or limitation | Needed for |
|---|---|---|
| GCC and G++ / Make / Git | 15.2.0 / 4.4.1 / 2.53.0 | C++, upstream builds and checkout |
| Verilator / Icarus | 5.032 / 12.0 | independent RTL from days 5–6, 14. Prefer Verilator for complex SV |
| GTKWave / Yosys | 3.3.126 / 0.52 | optional waveform viewing and generic synthesis. Check GUI access separately |
| NumPy / torch | absent from active Python | NumPy optional for models. PyTorch optional autograd check day 3. Defer large packages until requested |
| cocotb | 2.1.0 in separate /workspace/rtl/counter/.venv only | optional Python testbench. Use own environment or SV |
| SymbiYosys / OpenROAD / nextpnr-ecp5 | absent on inspected path | later formal, ASIC or FPGA implementation only |
| Vivado, Vitis HLS, Quartus | absent on inspected path | vendor rebuild or placement only |
| Java, sbt | absent on inspected path | upstream ViM-Q Spinal simulation. Generated Verilog avoids HLS regeneration |

Versions checked after sourcing the workstation helper. No upstream build tested. Check RISC-V compiler and project dependencies before RedMulE system simulation. See [existing workstation notes](../workstation/README.md). Avoid automatic installer targets.
