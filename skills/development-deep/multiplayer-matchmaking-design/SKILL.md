---
name: multiplayer-matchmaking-design
description: "Use when: Matchmaking must balance skill, latency and queue time."
license: MIT
---

# Multiplayer Matchmaking Design

Category: game

## When to use

Matchmaking must balance skill, latency and queue time. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Player pool size
- Regions
- Skill model

## Steps

1. Rate skill with Elo or Glicko updated per match.
2. Expand search radius over queue time: skill then ping.
3. Place servers by measured ping, not geography alone.
4. Handle parties with averaged skill and size constraints.
5. Backfill or dissolve matches on early disconnects per genre.
6. Monitor queue time percentiles per region and rank.

## Outputs

- Matchmaking balancing quality and wait time.

## Limits and pitfalls

- Small player pools force compromises; communicate queue state.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
