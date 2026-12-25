---
name: unity-ecs-dots-design
description: "Use when: Unity game needs thousands of simulated entities."
license: MIT
---

# Unity Ecs Dots Design

Category: game

## When to use

Unity game needs thousands of simulated entities. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Entity counts
- Systems
- Authoring workflow

## Steps

1. Model components as plain data structs IComponentData.
2. Write systems with Burst-compiled jobs over queries.
3. Bake GameObjects to entities via authoring components.
4. Use ECB for structural changes during iteration.
5. Profile with Entities journaling and profiler modules.
6. Keep managed references out of hot components.

## Outputs

- ECS simulation scaling to entity target.

## Limits and pitfalls

- DOTS learning curve steep; GameObjects fine below thresholds.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
