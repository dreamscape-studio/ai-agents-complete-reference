---
name: data-profiling-report
description: "Use when: Unknown dataset needs profiling before any analysis or modeling."
license: MIT
---

# Data Profiling Report

## When to use

Unknown dataset needs profiling before any analysis or modeling.

## Inputs

Dataset access; expected grain; consumers.

## Steps

1. Compute shape, types, nulls, cardinality, distributions
2. Check grain: what one row represents; test uniqueness
3. Find constant, near-constant, and ID-like columns
4. Examine correlations and suspicious perfect relationships
5. Flag quality issues ranked by analysis impact

## Output

Profile report with grain verdict and ranked issues.

## Quality checks

- Grain tested
- distributions shown
- issues ranked

## Limits

Profiling without grain check builds analysis on double-counted rows.
