# Tradeoff Matrix

**Category:** Analysis

## Purpose

Make tradeoffs explicit so choices can be defended.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a tradeoff matrix for [DECISION] with options [OPTIONS] and criteria [CRITERIA]. Score with evidence, show what each option sacrifices, identify dominated options (worse on everything), and present the Pareto frontier in plain language. Recommend based on my stated priorities [PRIORITIES] and show how different priorities change the winner.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A tradeoff matrix with dominated options removed and priority sensitivity.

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
| `[DECISION]` | the choice |
| `[OPTIONS]` | alternatives |
| `[CRITERIA]` | evaluation factors |
| `[PRIORITIES]` | what matters most |

## Expected output

A tradeoff matrix with dominated options removed and priority sensitivity.

## Tips and variants

- Naming sacrifices explicitly ends circular debates.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
