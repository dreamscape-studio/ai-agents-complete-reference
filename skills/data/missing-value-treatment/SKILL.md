---
name: missing-value-treatment
description: "Use when: Missing data biases analysis; treatment must match mechanism."
license: MIT
---

# Missing Value Treatment

## When to use

Missing data biases analysis; treatment must match mechanism.

## Inputs

Dataset; missingness patterns; analysis goal.

## Steps

1. Quantify missingness per column and row patterns
2. Investigate mechanism: random, systematic, or structural
3. Choose per column: drop, impute, flag-as-category, or model-based
4. Validate imputation against held-out known values
5. Report sensitivity: results with/without treatment

## Output

Treatment plan with mechanism analysis and sensitivity check.

## Quality checks

- Mechanism investigated
- imputation validated
- sensitivity reported

## Limits

Mean-imputing everything shrinks variance and fakes certainty.
