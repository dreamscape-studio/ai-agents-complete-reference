---
license: MIT
name: parallel-agent-dispatch
description: "Dispatch work to parallel agents without collisions: independent lanes, exclusive files, one accountable merge."
---

# Parallel Agent Dispatch

Original wording of an idea adopted from obra/superpowers (dispatching-parallel-agents) (MIT): https://github.com/obra/superpowers
No third-party text copied; attribution kept per licence.

## When to use
Dispatch work to parallel agents without collisions: independent lanes, exclusive files, one accountable merge.

## Steps
1. Lanes sharing no files and no open decisions.
2. Per lane: goal, exclusive paths, acceptance criteria, non-executor reviewer.
3. Launch together; follow with short pulses.
4. Whoever finishes takes the next lane; no idle agent.
5. Merge under one authority after review and tests.

## Output
A lane plan, deliveries, and one documented merge.

## Limits
- Parallel work on one file is a delayed collision.
- Source and licence: obra/superpowers (dispatching-parallel-agents) — MIT — https://github.com/obra/superpowers (idea adopted, wording original).
