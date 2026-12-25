---
name: fpga-verilog-verification
description: "Use when: FPGA design verification before synthesis."
license: MIT
---

# FPGA Verilog Verification

Category: embedded

## When to use

FPGA design verification before synthesis. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Modules
- Testbench
- Timing constraints

## Steps

1. Write self-checking testbenches with assertions SVA.
2. Simulate with Verilator or Icarus in CI on every commit.
3. Constrain clocks and IO delays in SDC/XDC files.
4. Check timing closure reports for negative slack paths.
5. Use formal verification for control FSMs where feasible.
6. Hardware-in-loop test on dev board before production.

## Outputs

- Verified RTL meeting timing closure.

## Limits and pitfalls

- Simulation passing does not guarantee timing or CDC safety.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
