# Deduplication Plan

**Category:** Data

## Purpose

Merge duplicate records without losing the best data.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan deduplication for [RECORDS] with fields [FIELDS]. Define exact and fuzzy matching rules, which record wins per field when merging, how to handle conflicts needing human review, audit trail requirements, and validation counts before and after. Estimate false-merge risk and how to sample-check it.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A matching and merging plan with audit and validation steps.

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
| `[RECORDS]` | customers, products, or similar |
| `[FIELDS]` | available attributes |

## Expected output

A matching and merging plan with audit and validation steps.

## Tips and variants

- A false merge is worse than a duplicate; bias rules accordingly.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
