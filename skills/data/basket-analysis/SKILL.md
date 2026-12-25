---
name: basket-analysis
description: "Use when: Co-purchase patterns for bundling/recommendations need support thresholds."
license: MIT
---

# Basket Analysis

## When to use

Co-purchase patterns for bundling/recommendations need support thresholds.

## Inputs

Transactions; item catalog; margin/availability.

## Steps

1. Mine association rules with support/confidence/lift floors
2. Filter trivial rules (popular with popular) via lift
3. Check seasonality and promotion artifacts
4. Validate rules on later period data
5. Recommend bundles respecting margin/stock

## Output

Association rules validated out-of-period.

## Quality checks

- Lift used
- artifacts checked
- later-period validated

## Limits

Confidence alone recommends bestsellers with everything.
