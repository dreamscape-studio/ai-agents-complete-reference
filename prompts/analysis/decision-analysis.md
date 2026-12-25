# Decision Analysis

**Category:** Analysis

## Purpose

Analyse a decision with options, uncertainty, and regret.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse this decision: [DECISION]. Options: [OPTIONS]. What I value: [VALUES]. Unknowns: [UNKNOWNS]. For each option: best, worst, and likely outcomes, reversibility, cost of delay, and what information would most change the choice. Recommend one with reasoning and name the condition that would flip it.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A structured decision analysis with a conditional recommendation.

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
| `[DECISION]` | the choice to make |
| `[OPTIONS]` | alternatives |
| `[VALUES]` | what matters |
| `[UNKNOWNS]` | key uncertainties |

## Expected output

A structured decision analysis with a conditional recommendation.

## Tips and variants

- Reversible decisions deserve speed; irreversible ones deserve evidence.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
