---
name: godot-gdscript-performance
description: "Use when: Godot game frame drops in GDScript heavy scenes."
license: MIT
---

# Godot Gdscript Performance

Category: game

## When to use

Godot game frame drops in GDScript heavy scenes. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Profiler data
- Node counts
- Physics usage

## Steps

1. Profile with Godot profiler monitors per frame section.
2. Cache node references; avoid get_node in _process.
3. Use physics layers/masks to cut collision checks.
4. Move heavy loops to C# or GDExtension when proven hot.
5. Pool frequently spawned nodes like bullets.
6. Reduce _process usage with signals and timers.

## Outputs

- Frame budget met with profiler evidence.

## Limits and pitfalls

- Premature native rewrite wastes time; profile first.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
