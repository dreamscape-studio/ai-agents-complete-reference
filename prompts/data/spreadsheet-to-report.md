# Spreadsheet to Report

**Category:** Data

## Purpose

Turn a workbook into a report people read.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn this spreadsheet summary into a report for [AUDIENCE]: [DATA_SUMMARY]. Purpose: [PURPOSE]. Structure: headline findings, supporting tables or chart descriptions, method and caveats in plain language, recommendations with owners, and an appendix note on data sources. Keep numbers consistent and show calculations for key figures.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A readable report with consistent numbers and caveats.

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
| `[AUDIENCE]` | report readers |
| `[DATA_SUMMARY]` | key tables and figures |
| `[PURPOSE]` | decision or update |

## Expected output

A readable report with consistent numbers and caveats.

## Tips and variants

- Reconcile every number in text against the source table before sending.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
