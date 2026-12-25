# Weighted Pros and Cons

**Category:** Analysis

## Purpose

Weigh pros and cons instead of merely counting them.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a weighted pros and cons analysis for [CHOICE]. Context: [CONTEXT]. List pros and cons, weight each by importance and certainty, score the balance, and run a sensitivity check: which single weight change reverses the conclusion? End with the strongest argument against your own conclusion.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A weighted balance with sensitivity and counter-argument.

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
| `[CHOICE]` | the option under consideration |
| `[CONTEXT]` | situation and constraints |

## Expected output

A weighted balance with sensitivity and counter-argument.

## Tips and variants

- Counting pros rewards splitting one benefit into five lines.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
