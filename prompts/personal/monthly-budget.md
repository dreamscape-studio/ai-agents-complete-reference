# Monthly Budget Builder

**Category:** Personal

## Purpose

Build a budget from real income and spending.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a monthly budget. Take-home income: [INCOME]. Fixed costs: [FIXED]. Variable spending estimates: [VARIABLE]. Debts: [DEBTS]. Goals: [GOALS]. Categorise spending, compare with a guideline split adapted to my situation, find realistic cuts ranked by pain versus saving, automate savings on payday, and set a weekly check-in routine.

How to work:
1. Fit the plan to real time, budget, energy, and household constraints.
2. Give concrete steps, quantities, and timings, not general advice.
3. Flag safety issues and anything needing a qualified professional.

Output format:
A categorised budget with ranked cuts and automation plan.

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
| `[INCOME]` | monthly take-home |
| `[FIXED]` | rent, bills, subscriptions |
| `[VARIABLE]` | food, transport, fun |
| `[DEBTS]` | balances and payments |
| `[GOALS]` | saving priorities |

## Expected output

A categorised budget with ranked cuts and automation plan.

## Tips and variants

- Budget from actual last-month spending, not hoped-for spending.
- Variant: ask for the minimum viable version first, then the fuller version once the habit or system sticks.
