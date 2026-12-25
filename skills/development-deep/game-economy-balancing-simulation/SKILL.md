---
name: game-economy-balancing-simulation
description: "Use when: Game economy inflation and progression pacing issues."
license: MIT
---

# Game Economy Balancing Simulation

Category: game

## When to use

Game economy inflation and progression pacing issues. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Currencies
- Sinks/sources
- Player segments

## Steps

1. Model sources and sinks spreadsheet simulation per player type.
2. Simulate Monte Carlo progression days to milestones.
3. Tune drop rates against target session rewards.
4. Telemetry dashboards currency balance percentiles over time.
5. Anti-inflation sinks scaling with player wealth.
6. Test economy changes on test server cohort first.

## Outputs

- Balanced economy simulation with telemetry loop.

## Limits and pitfalls

- Whale behaviour distorts averages; segment analysis essential.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
