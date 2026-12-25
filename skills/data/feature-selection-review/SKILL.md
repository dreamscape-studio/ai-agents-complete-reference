---
name: feature-selection-review
description: "Use when: Too many features hurt generalization and serving cost."
license: MIT
---

# Feature Selection Review

## When to use

Too many features hurt generalization and serving cost.

## Inputs

Feature matrix; model type; sample size.

## Steps

1. Remove constant/near-duplicate/high-missing features
2. Rank by importance with permutation on validation
3. Try recursive elimination watching validation curve
4. Keep features with serving cost in mind
5. Verify selected set stability across seeds/folds

## Output

Lean feature set with stability evidence.

## Quality checks

- Validation-guided
- stability checked
- serving cost considered

## Limits

Selecting features on full data leaks test information.
