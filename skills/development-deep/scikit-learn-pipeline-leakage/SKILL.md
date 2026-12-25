---
name: scikit-learn-pipeline-leakage
description: "Use when: ML validation scores too good; leakage suspected."
license: MIT
---

# Scikit Learn Pipeline Leakage

Category: ml-data

## When to use

ML validation scores too good; leakage suspected. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Features
- Target definition
- Split strategy

## Steps

1. Fit preprocessing inside Pipeline so CV refits per fold.
2. Split by time or group when rows are correlated.
3. Audit features for post-outcome information availability.
4. Use ColumnTransformer for numeric/categorical handling.
5. Nested CV when tuning hyperparameters extensively.
6. Hold out final test set touched once.

## Outputs

- Leakage-free evaluation pipeline.

## Limits and pitfalls

- Target leakage often hides in aggregated historical features.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
