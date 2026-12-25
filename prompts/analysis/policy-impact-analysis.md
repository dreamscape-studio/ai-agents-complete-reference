# Policy Impact Analysis

**Category:** Analysis

## Purpose

Analyse who gains, who pays, and what breaks.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse the impact of policy [POLICY] in [CONTEXT]. Cover intended effects, affected groups with gains and losses, implementation requirements, behavioural responses and loopholes, costs and who bears them, evidence from comparable places, and indicators to monitor after adoption. Separate short-term from long-term effects.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A distributional impact analysis with monitoring indicators.

Quality checks before you finish:
- Evidence quality is weighed, not merely counted.
- Absolute and relative figures are not confused.
- The recommendation states its own fragility and next evidence to gather.

Constraints:
- Distinguish correlation from causation and flag where data cannot settle the question.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[POLICY]` | the proposed rule or programme |
| `[CONTEXT]` | place and current state |

## Expected output

A distributional impact analysis with monitoring indicators.

## Tips and variants

- Every policy has losers; naming them is analysis, not opposition.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
