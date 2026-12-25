# Dataset Exploration Plan

**Category:** Data

## Purpose

Explore a new dataset systematically before analysing.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I have a dataset about [SUBJECT] with columns [COLUMNS] and about [ROW_COUNT] rows. Plan an exploration: shape and types, missing values, duplicates, distributions, outliers, relationships worth checking, and questions the data can and cannot answer. Give the checks in order with what each result would mean.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
An ordered exploration plan with interpretation guidance.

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
| `[SUBJECT]` | what the data describes |
| `[COLUMNS]` | column names and types |
| `[ROW_COUNT]` | approximate size |

## Expected output

An ordered exploration plan with interpretation guidance.

## Tips and variants

- Read the data dictionary before the data; definitions prevent false discoveries.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
