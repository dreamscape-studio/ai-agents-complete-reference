---
name: regression-analysis-design
description: "Use when: Relationship modeling needs specification and diagnostics, not just fit."
license: MIT
---

# Regression Analysis Design

## When to use

Relationship modeling needs specification and diagnostics, not just fit.

## Inputs

Outcome; predictors; data collection process.

## Steps

1. Choose model family by outcome type
2. Check linearity, residuals, influential points
3. Handle collinearity; interpret coefficients cautiously
4. Validate out-of-sample, not only in-sample R2
5. Report uncertainty and limitations plainly

## Output

Regression with diagnostics and validation.

## Quality checks

- Residuals inspected
- influence checked
- out-of-sample reported

## Limits

High R2 with leaked predictor predicts nothing new.
