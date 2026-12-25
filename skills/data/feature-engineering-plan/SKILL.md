---
name: feature-engineering-plan
description: "Use when: Raw fields need features capturing domain signal."
license: MIT
---

# Feature Engineering Plan

## When to use

Raw fields need features capturing domain signal.

## Inputs

Raw data; target definition; domain knowledge.

## Steps

1. Brainstorm features from domain mechanisms, not brute force
2. Encode categoricals, dates, text appropriately
3. Create interaction/ratio features with meaning
4. Check each feature availability at prediction time
5. Measure feature importance stability across folds

## Output

Feature set with availability-at-prediction check.

## Quality checks

- Domain-driven
- prediction-time availability verified
- stability checked

## Limits

Feature using post-outcome data leaks and inflates scores.
