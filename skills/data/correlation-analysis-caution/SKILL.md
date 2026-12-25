---
name: correlation-analysis-caution
description: "Use when: Correlations are being read as causes in stakeholder reports."
license: MIT
---

# Correlation Analysis Caution

## When to use

Correlations are being read as causes in stakeholder reports.

## Inputs

Dataset; candidate variables; decision at stake.

## Steps

1. Compute correlations with scatterplots, not coefficients alone
2. Check confounders and Simpson's paradox by segment
3. Test lag/lead relationships for time series
4. State alternative explanations explicitly
5. Recommend experiment or quasi-experiment for causal claim

## Output

Correlation report with confounder analysis.

## Quality checks

- Plots inspected
- segments checked
- causal language disciplined

## Limits

Correlation coefficient without plot hides nonlinear traps.
