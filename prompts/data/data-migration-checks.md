# Data Migration Checks

**Category:** Data

## Purpose

Verify a migration moved everything, correctly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design validation checks for migrating [DATA] from [SOURCE] to [TARGET]. Cover record counts, sums and checksums, referential integrity, sampled record comparison, edge cases (nulls, encodings, time zones), performance sanity, and sign-off criteria. Include a rollback trigger definition and a post-migration monitoring list.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A migration validation suite with sign-off and rollback criteria.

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
| `[DATA]` | what moves |
| `[SOURCE]` | old system |
| `[TARGET]` | new system |

## Expected output

A migration validation suite with sign-off and rollback criteria.

## Tips and variants

- Reconcile money totals to the cent; approximate is failed.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
