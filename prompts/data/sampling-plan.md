# Sampling Plan

**Category:** Data

## Purpose

Sample representatively within real constraints.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a sampling plan to learn about [POPULATION] regarding [QUESTION]. Constraints: [CONSTRAINTS]. Cover sampling frame, method (random, stratified, convenience with corrections), sample size reasoning in plain terms, non-response handling, and biases to disclose. Give a practical recruitment script outline if people are involved.

How to work:
1. Define every metric, denominator, and time window before calculating.
2. Show methods and sample sizes so results can be reproduced.
3. Separate findings from recommendations, and state limitations.

Output format:
A feasible sampling plan with bias disclosure.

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
| `[POPULATION]` | who or what to learn about |
| `[QUESTION]` | what to estimate |
| `[CONSTRAINTS]` | time, budget, access |

## Expected output

A feasible sampling plan with bias disclosure.

## Tips and variants

- A biased large sample loses to a representative small one.
- Variant: paste a small sample of real rows (anonymised) so the method is tested against your actual data shape.
