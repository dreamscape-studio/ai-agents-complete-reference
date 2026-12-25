# Chart Critique

**Category:** Data

## Purpose

Critique a chart for honesty and readability.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Critique this chart described as: [CHART_DESCRIPTION]. Intended message: [MESSAGE]. Check axis choices and truncation, scale honesty, labelling, colour use including colour-blind safety, data-to-ink balance, and whether the visual emphasis matches the numbers. Give a revised specification I can rebuild from.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A honesty and readability critique with a rebuild spec.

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
| `[CHART_DESCRIPTION]` | type, axes, values, labels |
| `[MESSAGE]` | what it should show |

## Expected output

A honesty and readability critique with a rebuild spec.

## Tips and variants

- Truncated axes exaggerate; if you must truncate, label it loudly.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
