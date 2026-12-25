---
name: cross-validation-design
description: "Use when: Validation scheme must match data structure and deployment."
license: MIT
---

# Cross Validation Design

## When to use

Validation scheme must match data structure and deployment.

## Inputs

Data structure; grouping/time; sample size.

## Steps

1. Choose folds respecting groups/time/stratification
2. Repeat with different seeds for variance estimate
3. Keep preprocessing inside folds via pipelines
4. Report mean and spread across folds
5. Watch fold size vs rare class counts

## Output

CV scheme matched to structure with variance.

## Quality checks

- Structure respected
- preprocessing fold-safe
- spread reported

## Limits

Plain KFold on grouped data leaks entity identity.
