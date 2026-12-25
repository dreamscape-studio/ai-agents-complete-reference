---
name: game-ai-behaviour-trees
description: "Use when: NPC AI needs readable, tunable behaviour."
license: MIT
---

# Game AI Behaviour Trees

Category: game

## When to use

NPC AI needs readable, tunable behaviour. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Npc roles
- Sensors
- Action set

## Steps

1. Design behaviour tree nodes: selector, sequence, decorator, leaf.
2. Blackboard for shared perception data with typed keys.
3. Tick AI at staggered intervals, not every frame for all NPCs.
4. Debug visualise active node path in editor.
5. Tune via data assets designers can edit without code.
6. Test scenarios: patrol, chase, lose target, return.

## Outputs

- Tunable behaviour trees with debug view.

## Limits and pitfalls

- Behaviour trees for simple AI add needless complexity.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
