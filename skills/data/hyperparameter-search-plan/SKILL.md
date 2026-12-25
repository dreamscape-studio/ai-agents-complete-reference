---
name: hyperparameter-search-plan
description: "Use when: Tuning needs budget-aware search without overfitting validation."
license: MIT
---

# Hyperparameter Search Plan

## When to use

Tuning needs budget-aware search without overfitting validation.

## Inputs

Model; parameter space; compute budget; validation scheme.

## Steps

1. Define search space from prior knowledge ranges
2. Random/Bayesian search over grid for many params
3. Use cross-validation inside search; nested if reporting unbiased score
4. Cap budget; early-stop poor trials
5. Retrain best config; confirm on locked test once

## Output

Search plan with budget and unbiased final estimate.

## Quality checks

- Space reasoned
- budget capped
- test touched once

## Limits

Tuning until validation looks great overfits validation.
