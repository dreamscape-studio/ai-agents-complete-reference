# Data Story Presentation

**Category:** Data

## Purpose

Turn analysis into a story decision-makers follow.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn this analysis into a presentation story for [AUDIENCE]: [FINDINGS]. Decision needed: [DECISION]. Structure: situation, complication, evidence in three acts with one chart idea each, recommendation, risks, and appendix material. Write slide headlines as conclusions and speaker notes for the hardest slide.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A narrative deck outline with conclusion headlines.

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
| `[AUDIENCE]` | who decides |
| `[FINDINGS]` | analysis results |
| `[DECISION]` | what you need from them |

## Expected output

A narrative deck outline with conclusion headlines.

## Tips and variants

- Headlines as conclusions let busy readers skim the argument.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
