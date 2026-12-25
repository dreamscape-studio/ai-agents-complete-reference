# Price Comparison Analysis

**Category:** Analysis

## Purpose

Compare prices on total cost, not sticker price.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Compare these options on total cost: [OPTIONS]. Usage pattern: [USAGE]. Period: [PERIOD]. Include purchase, consumables, maintenance, time costs, switching or exit costs, and resale or residual value. Show cost per unit of use, break-even usage between options, and non-price factors that could justify paying more.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A total-cost comparison with break-even usage.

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
| `[OPTIONS]` | products or plans with prices |
| `[USAGE]` | how much you use |
| `[PERIOD]` | comparison horizon |

## Expected output

A total-cost comparison with break-even usage.

## Tips and variants

- The cheapest sticker often rents you the difference later.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
