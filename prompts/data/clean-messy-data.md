# Clean Messy Data Plan

**Category:** Data

## Purpose

Clean data without silently destroying information.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Here is a sample of my messy data: [SAMPLE]. Problems I see: [PROBLEMS]. Give a cleaning plan: standardising formats, handling missing values with justification per column, deduplication rules, outlier treatment, and validation checks after cleaning. State what to log so cleaning is reproducible, and what never to overwrite.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A reproducible cleaning plan with validation checks.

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
| `[SAMPLE]` | representative rows |
| `[PROBLEMS]` | known messiness |

## Expected output

A reproducible cleaning plan with validation checks.

## Tips and variants

- Keep the raw data untouched; clean into a new version every time.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
