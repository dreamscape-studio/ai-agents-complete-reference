# Pandas Task Helper

**Category:** Data

## Purpose

Get pandas code with explanation and checks.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
In Python pandas, I need to [TASK]. My dataframe has columns [COLUMNS] and sample rows: [SAMPLE]. Give code with brief comments, explain the key operations, show expected output shape, add assertion checks for row counts and nulls, and warn about common pitfalls like chained assignment or dtype surprises.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
Working pandas code with checks and pitfall warnings.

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
| `[TASK]` | the transformation or analysis |
| `[COLUMNS]` | dataframe columns |
| `[SAMPLE]` | example rows |

## Expected output

Working pandas code with checks and pitfall warnings.

## Tips and variants

- Assertions after each step turn silent corruption into loud errors.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
