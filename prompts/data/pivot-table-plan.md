# Pivot Table Plan

**Category:** Data

## Purpose

Plan pivots that answer the question in one view.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
My data has columns [COLUMNS] about [SUBJECT]. Question I need to answer: [QUESTION]. Design the pivot: rows, columns, values, filters, sorting, and calculated fields. Explain how to read the result, what to check for misleading totals, and a second pivot that would challenge the first one's conclusion.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A pivot design with reading guide and a challenge view.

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
| `[COLUMNS]` | data columns |
| `[SUBJECT]` | what rows represent |
| `[QUESTION]` | the business question |

## Expected output

A pivot design with reading guide and a challenge view.

## Tips and variants

- Check grand totals against raw sums; filters hide rows silently.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
