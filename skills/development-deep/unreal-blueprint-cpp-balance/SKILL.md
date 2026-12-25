---
name: unreal-blueprint-cpp-balance
description: "Use when: Unreal project Blueprints become unmaintainable graphs."
license: MIT
---

# Unreal Blueprint C++ Balance

Category: game

## When to use

Unreal project Blueprints become unmaintainable graphs. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Systems list
- Performance needs
- Team skills

## Steps

1. Prototype in Blueprint, move hot/complex logic to C++.
2. Expose C++ base classes with BlueprintImplementableEvents.
3. Keep data in DataAssets and DataTables, not graph constants.
4. Profile Blueprint VM cost with stat game.
5. Version control binary assets with Git LFS and locking.
6. Document graph entry points with comments and reroute nodes.

## Outputs

- Maintainable Blueprint/C++ split.

## Limits and pitfalls

- Blueprint diffs are opaque; small graphs review better.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
