---
name: cardinality-analysis
description: "Use when: High-cardinality columns break grouping, encoding, and joins."
license: MIT
---

# Cardinality Analysis

## When to use

High-cardinality columns break grouping, encoding, and joins.

## Inputs

Dataset; grouping/encoding plans; memory limits.

## Steps

1. Measure distinct counts and value frequency tails
2. Classify: ID-like, categorical, free text
3. Decide top-N plus other bucketing where apt
4. Check cardinality growth over time for ID leakage
5. Flag columns unsuitable as dimensions

## Output

Cardinality report with handling per column.

## Quality checks

- Tails examined
- ID-like flagged
- growth checked

## Limits

Grouping by near-unique column produces one-row groups.
