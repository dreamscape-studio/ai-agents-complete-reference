# Cost-Benefit Analysis

**Category:** Analysis

## Purpose

Compare costs and benefits including the unpriced ones.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Run a cost-benefit analysis for [PROPOSAL] over [PERIOD]. Costs: [COSTS]. Benefits: [BENEFITS]. Monetise what reasonably can be, list non-monetised effects separately with who experiences them, discount future values with stated rate, test sensitivity to key assumptions, and give a recommendation with its fragility noted.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A monetised plus non-monetised analysis with sensitivity.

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
| `[PROPOSAL]` | the project or purchase |
| `[PERIOD]` | horizon |
| `[COSTS]` | known costs |
| `[BENEFITS]` | expected benefits |

## Expected output

A monetised plus non-monetised analysis with sensitivity.

## Tips and variants

- Who bears costs and who gains benefits is part of the answer.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
