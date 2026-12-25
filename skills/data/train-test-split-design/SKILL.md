---
name: train-test-split-design
description: "Use when: Model evaluation needs split matching deployment reality."
license: MIT
---

# Train Test Split Design

## When to use

Model evaluation needs split matching deployment reality.

## Inputs

Dataset; time structure; entity grouping.

## Steps

1. Split by time for forecasting, by entity for generalization to new entities
2. Prevent leakage: duplicates/groups across split
3. Stratify for class balance where random split valid
4. Lock test set; tune on validation only
5. Document split logic with dataset version

## Output

Leakage-safe split design.

## Quality checks

- Time/group structure respected
- test locked
- documented

## Limits

Random split on time series leaks future into training.
