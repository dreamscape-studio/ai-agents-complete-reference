# Break-Even Analysis

**Category:** Business

## Purpose

Find the sales level where the business stops losing money.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Calculate break-even for [BUSINESS]. Fixed monthly costs: [FIXED_COSTS]. Price per unit: [PRICE]. Variable cost per unit: [VARIABLE_COST]. Show units and revenue needed monthly, the margin of safety at my expected sales of [EXPECTED_SALES], and how break-even moves if price drops 10 percent or costs rise 10 percent. Show your arithmetic.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
Break-even units and revenue with sensitivity to price and cost changes.

Quality checks before you finish:
- Costs include the owner's time and salary where relevant.
- Recommendations name the condition that would change them.
- Nothing depends on a single optimistic assumption.

Constraints:
- Flag anything needing a qualified professional (legal, tax, accounting) instead of presenting it as settled.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[BUSINESS]` | what is sold |
| `[FIXED_COSTS]` | rent, salaries, subscriptions |
| `[PRICE]` | selling price |
| `[VARIABLE_COST]` | cost per sale |
| `[EXPECTED_SALES]` | realistic monthly units |

## Expected output

Break-even units and revenue with sensitivity to price and cost changes.

## Tips and variants

- Include your own salary in fixed costs or the break-even is fiction.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
