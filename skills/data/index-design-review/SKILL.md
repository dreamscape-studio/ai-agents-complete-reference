---
name: index-design-review
description: "Use when: Indexes are missing, redundant, or hurting writes."
license: MIT
---

# Index Design Review

## When to use

Indexes are missing, redundant, or hurting writes.

## Inputs

Query patterns; existing indexes; write volume.

## Steps

1. Map top queries to index column order (equality, range, sort)
2. Find unused and duplicate-prefix indexes to drop
3. Consider covering indexes for hot read paths
4. Price write amplification per added index
5. Verify planner actually uses new index

## Output

Index changes with usage verification.

## Quality checks

- Column order reasoned
- unused dropped
- planner use confirmed

## Limits

Indexing every column slows writes and bloats storage.
