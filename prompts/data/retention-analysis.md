# Retention Analysis

**Category:** Data

## Purpose

Understand who stays, who leaves, and when.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse retention for [PRODUCT] with data described as [DATA]. Define retention precisely for this product, choose cohort and period views, identify the moment of highest drop-off, compare retained versus churned user behaviour early on, and propose three retention experiments ranked by expected impact. Flag survivorship bias traps.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A retention analysis with drop-off moment and experiments.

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
| `[PRODUCT]` | the product or service |
| `[DATA]` | available usage data |

## Expected output

A retention analysis with drop-off moment and experiments.

## Tips and variants

- Early behaviour differences are your best retention lever.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
