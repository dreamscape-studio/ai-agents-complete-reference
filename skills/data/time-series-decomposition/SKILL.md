---
name: time-series-decomposition
description: "Use when: Series needs trend/seasonality separation before forecasting."
license: MIT
---

# Time Series Decomposition

## When to use

Series needs trend/seasonality separation before forecasting.

## Inputs

Series history; frequency; known events.

## Steps

1. Plot series; identify trend, seasonal period, outliers
2. Decompose additive vs multiplicative by variance pattern
3. Adjust calendar effects: trading days, holidays
4. Examine remainder for structure left unexplained
5. Use components to sanity-check forecast behavior

## Output

Decomposition with calendar adjustments.

## Quality checks

- Seasonality period justified
- remainder unstructured
- holidays handled

## Limits

Decomposing with wrong period invents seasonal patterns.
