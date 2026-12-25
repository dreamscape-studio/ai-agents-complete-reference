# Trend Interpretation

**Category:** Analysis

## Purpose

Interpret a trend without extrapolating it off a cliff.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Interpret this trend: [TREND_DATA] in [CONTEXT]. Cover what is actually changing versus measurement changes, drivers, whether growth is linear, exponential, or saturating, who is affected first, historical parallels, and what would signal reversal. Give implications for [MY_SITUATION] at one, three, and five years with confidence levels.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
An interpretation with drivers, limits, and timed implications.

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
| `[TREND_DATA]` | the observed change |
| `[CONTEXT]` | field and place |
| `[MY_SITUATION]` | your position |

## Expected output

An interpretation with drivers, limits, and timed implications.

## Tips and variants

- Every trend has a ceiling; find the constraint that imposes it.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
