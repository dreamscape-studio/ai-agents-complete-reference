# Correlation vs Causation Check

**Category:** Data

## Purpose

Test whether a relationship deserves a causal claim.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
I observe that [OBSERVED_RELATIONSHIP] in [CONTEXT]. Help me assess causality: plausible mechanisms, confounders that could explain both, reverse-causation possibilities, what evidence would strengthen or weaken a causal claim, and a feasible experiment or natural comparison. End with language I can safely use in a report.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A causal assessment with confounders and safe report language.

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
| `[OBSERVED_RELATIONSHIP]` | the pattern found |
| `[CONTEXT]` | setting and data |

## Expected output

A causal assessment with confounders and safe report language.

## Tips and variants

- Safe language now beats a retraction later.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
