# Forecasting Approach

**Category:** Data

## Purpose

Choose a forecasting method that fits your data and horizon.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I need to forecast [QUANTITY] over [HORIZON]. Historical data: [HISTORY]. Known drivers and seasonality: [DRIVERS]. Recommend an approach (naive, trend, seasonal, regression, or scenario-based), data preparation, how to validate against held-out history, uncertainty ranges to present, and how often to reforecast.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A validated forecasting approach with uncertainty presentation.

Quality checks before you finish:
- Totals reconcile with the source data and filters are disclosed.
- Uncertainty, bias, and missing data are stated in plain language.
- No personal data is exposed; aggregation is preferred when sharing.

Constraints:
- Never silently delete outliers or records; document every exclusion and its effect.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[QUANTITY]` | what to predict |
| `[HORIZON]` | forecast period |
| `[HISTORY]` | available past data |
| `[DRIVERS]` | seasonality and known influences |

## Expected output

A validated forecasting approach with uncertainty presentation.

## Tips and variants

- Always beat the naive forecast first; complexity must earn its place.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
