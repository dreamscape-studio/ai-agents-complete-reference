---
name: game-netcode-rollback
description: "Use when: Fighting or action game needs rollback netcode."
license: MIT
---

# Game Netcode Rollback

Category: game

## When to use

Fighting or action game needs rollback netcode. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Tick rate
- Determinism
- Input delay budget

## Steps

1. Simulate deterministically with fixed timestep and seeded RNG.
2. Buffer inputs and predict remote inputs per frame.
3. Save and restore state snapshots for rollback frames.
4. Use GGPO-style sync test to verify determinism.
5. Measure rollback frames under simulated latency and jitter.
6. Separate rendering interpolation from simulation state.

## Outputs

- Deterministic rollback netcode verified by sync test.

## Limits and pitfalls

- Floating point non-determinism across platforms breaks rollback.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
