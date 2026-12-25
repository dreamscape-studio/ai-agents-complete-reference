# Chart Choice Advisor

**Category:** Data

## Purpose

Pick the chart that matches the comparison you are making.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I want to show [MESSAGE] using data with [VARIABLES] for [AUDIENCE]. Recommend the best chart type and two alternatives, explain what each emphasises and hides, specify axes, ordering, and labelling, and warn against the tempting wrong chart for this data. Include a title that states the takeaway.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A justified chart choice with design specifics and a takeaway title.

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
| `[MESSAGE]` | the point to communicate |
| `[VARIABLES]` | data fields and types |
| `[AUDIENCE]` | who will read it |

## Expected output

A justified chart choice with design specifics and a takeaway title.

## Tips and variants

- Titles that state conclusions beat titles that name variables.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
