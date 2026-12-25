---
name: price-elasticity-estimation
description: "Use when: Pricing decisions need demand sensitivity estimate with caveats."
license: MIT
---

# Price Elasticity Estimation

## When to use

Pricing decisions need demand sensitivity estimate with caveats.

## Inputs

Price/sales history; promotions; competitor context.

## Steps

1. Isolate price variation from promotion/season effects
2. Use log-log model or experiment data where available
3. Segment elasticity by product/customer type
4. Check endogeneity: prices raised when demand high
5. Present elasticity with confidence interval and range validity

## Output

Elasticity estimate with validity range.

## Quality checks

- Confounders addressed
- segments separate
- interval reported

## Limits

Historical price-demand correlation reverses causality.
