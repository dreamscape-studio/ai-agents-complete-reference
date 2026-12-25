# Sensitivity Analysis

**Category:** Analysis

## Purpose

Find which assumptions your conclusion depends on.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Run sensitivity analysis on [MODEL_OR_DECISION]. Key assumptions and ranges: [ASSUMPTIONS]. Vary each assumption across its plausible range, show effect on the outcome, rank assumptions by influence, identify break-even values where the decision flips, and recommend where to spend effort reducing uncertainty.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
An influence ranking with flip points and research priorities.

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
| `[MODEL_OR_DECISION]` | the calculation or choice |
| `[ASSUMPTIONS]` | inputs with ranges |

## Expected output

An influence ranking with flip points and research priorities.

## Tips and variants

- Reduce uncertainty where it changes decisions, not where it is easy.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
