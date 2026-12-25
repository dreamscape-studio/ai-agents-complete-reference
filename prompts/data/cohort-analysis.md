# Cohort Analysis Plan

**Category:** Data

## Purpose

See whether newer users behave better than older ones.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan a cohort analysis for [PRODUCT_OR_SERVICE]. Cohort definition options: [COHORT_BASIS]. Behaviour to track: [BEHAVIOUR]. Period: [PERIOD]. Specify cohort table structure, retention or value metrics per period, how to handle incomplete recent cohorts, and patterns that would indicate improving or worsening quality.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A cohort table design with interpretation patterns.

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
| `[PRODUCT_OR_SERVICE]` | what users use |
| `[COHORT_BASIS]` | signup month, first purchase, and so on |
| `[BEHAVIOUR]` | action tracked |
| `[PERIOD]` | time window |

## Expected output

A cohort table design with interpretation patterns.

## Tips and variants

- Recent cohorts always look worse; they have had less time.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
