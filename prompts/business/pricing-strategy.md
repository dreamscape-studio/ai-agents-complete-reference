# Pricing Strategy

**Category:** Business

## Purpose

Set prices from value, costs, and market anchors.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a pricing strategy for [OFFER] sold to [CUSTOMERS]. Costs: [COSTS]. Competitor prices: [COMPETITOR_PRICES]. Propose three tiers with what each includes and excludes, the anchor logic, discount rules that protect margin, and a price test I can run in [TEST_PERIOD] with a decision rule stated in advance.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
Tiered pricing with margin logic and a pre-committed price test.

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
| `[OFFER]` | product or service |
| `[CUSTOMERS]` | buyer type |
| `[COSTS]` | unit and fixed costs |
| `[COMPETITOR_PRICES]` | known market prices |
| `[TEST_PERIOD]` | how long you can test |

## Expected output

Tiered pricing with margin logic and a pre-committed price test.

## Tips and variants

- Price is a signal of quality; the cheapest tier shapes how all tiers are read.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
