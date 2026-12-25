---
name: godot-scene-architecture
description: "Use when: Godot project scenes tangle into unmaintainable webs."
license: MIT
---

# Godot Scene Architecture

Category: game

## When to use

Godot project scenes tangle into unmaintainable webs. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Scene tree
- Signals
- Autoloads usage

## Steps

1. Compose small scenes with single responsibility each.
2. Communicate upward via signals, downward via method calls.
3. Use autoloads only for truly global services like audio.
4. Type node references with @onready and unique names %Node.
5. Use resources for shared data like item definitions.
6. Test scenes in isolation with GUT framework.

## Outputs

- Decoupled Godot scenes with signal contracts.

## Limits and pitfalls

- Deep get_node paths break on any restructure.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
