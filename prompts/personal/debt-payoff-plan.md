# Debt Payoff Plan

**Category:** Personal

## Purpose

Pay off debts in an order that saves money and morale.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan debt payoff. Debts with balances, rates, minimums: [DEBTS]. Extra monthly amount available: [EXTRA]. Compare avalanche (highest rate first) and snowball (smallest balance first) with total interest and payoff dates for each, recommend one given my motivation style [STYLE], and include safeguards: emergency buffer, avoiding new debt, and what to do with freed payments.

How to work:
1. Fit the plan to real time, budget, energy, and household constraints.
2. Give concrete steps, quantities, and timings, not general advice.
3. Flag safety issues and anything needing a qualified professional.

Output format:
A compared payoff plan with dates, interest, and safeguards.

Quality checks before you finish:
- The plan survives a tired, busy week, not only a motivated one.
- Costs and effort are estimated honestly.
- There is a simple way to track whether it is working.

Constraints:
- General information only where health, finance, or safety is concerned; professional advice governs personal decisions.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[DEBTS]` | list with rate and minimum each |
| `[EXTRA]` | additional monthly payment |
| `[STYLE]` | what keeps you motivated |

## Expected output

A compared payoff plan with dates, interest, and safeguards.

## Tips and variants

- The best method is the one you will still follow in month nine.
- Variant: ask for the minimum viable version first, then the fuller version once the habit or system sticks.
