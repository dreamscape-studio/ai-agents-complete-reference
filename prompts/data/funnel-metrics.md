# Funnel Metrics Analysis

**Category:** Data

## Purpose

Measure a funnel stage by stage with honest denominators.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse this funnel for [PROCESS]: [STAGES_AND_COUNTS]. Calculate stage and overall conversion, time between stages if available, where the largest absolute loss occurs, segmentation worth checking (source, device, cohort), and hypotheses per leak with a test for each. Flag tracking gaps that could fake a leak.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A stage-by-stage funnel analysis with tests per leak.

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
| `[PROCESS]` | signup, purchase, onboarding, and so on |
| `[STAGES_AND_COUNTS]` | stage volumes |

## Expected output

A stage-by-stage funnel analysis with tests per leak.

## Tips and variants

- Absolute loss prioritises; percentages alone mislead.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
