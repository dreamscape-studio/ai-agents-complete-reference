---
name: procedural-level-generation
description: "Use when: Procedural levels must be playable and varied."
license: MIT
---

# Procedural Level Generation

Category: game

## When to use

Procedural levels must be playable and varied. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Genre constraints
- Seed handling
- Validation rules

## Steps

1. Generate with seeded RNG for reproducible bug reports.
2. Validate reachability with flood fill or pathfinding pass.
3. Constrain generation with authored chunks or grammars.
4. Score layouts for difficulty and reject outliers.
5. Playtest metrics: completion rate per seed cohort.
6. Expose seed sharing for community levels.

## Outputs

- Playable generated levels with validation gate.

## Limits and pitfalls

- Pure randomness produces bland or impossible layouts.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
