---
name: strangler-fig-migration-plan
description: "Use when: Legacy system needs incremental replacement, not big-bang rewrite."
license: MIT
---

# Strangler Fig Migration Plan

## When to use

Legacy system needs incremental replacement, not big-bang rewrite.

## Inputs

System boundaries; traffic; data ownership; capacity.

## Steps

1. Find seam where requests route old vs new
2. Pick first slice: low coupling, high learning
3. Design data sync or single-writer rules for transition
4. Define per-slice cutover/rollback criteria with signals
5. Sequence slices; state legacy deletion criteria

## Output

Slice plan with routing, data, rollback design.

## Quality checks

- First slice independently shippable
- rollback rehearsed on paper
- deletion criteria explicit

## Limits

No dual-write slices without conflict strategy.
