---
name: renpy-visual-novel-engineering
description: "Use when: Ren'Py visual novel structure and save compatibility."
license: MIT
---

# RenPy Visual Novel Engineering

Category: game

## When to use

Ren'Py visual novel structure and save compatibility. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Story script size
- Assets
- Platforms

## Steps

1. Script labels and menus organised per chapter files.
2. Persistent data and save compatibility across updates.
3. Image definitions with layered sprites expression system.
4. Rollback and skip settings respecting player choices.
5. Build distributions Windows/macOS/Android via Ren'Py launcher.
6. Test playthrough paths automated with lint and warp.

## Outputs

- Shippable Ren'Py visual novel.

## Limits and pitfalls

- Changing variable names breaks existing player saves.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
