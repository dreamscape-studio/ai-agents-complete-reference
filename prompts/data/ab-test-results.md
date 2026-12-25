# Interpret A/B Test Results

**Category:** Data

## Purpose

Read test results without fooling yourself.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Interpret these A/B test results: [RESULTS]. Test ran [DURATION] on [TRAFFIC]. Cover statistical significance in plain language, practical significance (effect size versus cost), segment surprises, novelty or seasonality effects, and a ship, iterate, or kill recommendation with reasoning. State what additional data would change the call.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A plain-language interpretation with a ship or kill recommendation.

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
| `[RESULTS]` | variant metrics and sample sizes |
| `[DURATION]` | how long it ran |
| `[TRAFFIC]` | who was included |

## Expected output

A plain-language interpretation with a ship or kill recommendation.

## Tips and variants

- A significant result can still be too small to matter.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
