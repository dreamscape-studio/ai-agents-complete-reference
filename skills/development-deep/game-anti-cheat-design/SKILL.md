---
name: game-anti-cheat-design
description: "Use when: Multiplayer game cheating undermines fairness."
license: MIT
---

# Game Anti Cheat Design

Category: game

## When to use

Multiplayer game cheating undermines fairness. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Game genre
- Server authority
- Platform

## Steps

1. Server authoritative movement and hit validation.
2. Sanity checks speed, teleport, fire rate server-side.
3. Obfuscate client but assume client compromised.
4. Behavioural detection statistics for aimbots and wallhacks.
5. Kernel anti-cheat evaluation vs privacy and compatibility cost.
6. Ban waves with evidence retention and appeal process.

## Outputs

- Anti-cheat layers server-first design.

## Limits and pitfalls

- Client anti-cheat alone is speed bump, not solution.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
