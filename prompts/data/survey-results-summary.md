# Survey Results Summary

**Category:** Data

## Purpose

Summarise survey data without overstating it.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Summarise these survey results: [RESULTS]. Respondents: [RESPONDENTS]. Report headline findings with sample sizes, margins of uncertainty in plain terms, subgroup differences worth noting, open-text themes with representative quotes, and limitations (who did not respond, leading questions). Separate findings from recommendations.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A findings summary with uncertainty and limitations stated.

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
| `[RESULTS]` | the data or summary tables |
| `[RESPONDENTS]` | who answered and how many |

## Expected output

A findings summary with uncertainty and limitations stated.

## Tips and variants

- Non-respondents are data too; ask who stayed silent.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
