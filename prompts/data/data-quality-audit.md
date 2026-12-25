# Data Quality Audit

**Category:** Data

## Purpose

Audit data quality before it poisons decisions.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a data quality audit for [DATASET] used for [PURPOSE]. Checks: completeness, validity, consistency across systems, uniqueness, timeliness, and accuracy against a trusted source. For each check give the test, acceptable threshold, and remediation owner. Prioritise by decision impact and propose ongoing monitoring.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A prioritised quality audit with thresholds and owners.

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
| `[DATASET]` | the data and its source |
| `[PURPOSE]` | decisions it feeds |

## Expected output

A prioritised quality audit with thresholds and owners.

## Tips and variants

- Quality is fitness for a purpose; state the purpose first.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
