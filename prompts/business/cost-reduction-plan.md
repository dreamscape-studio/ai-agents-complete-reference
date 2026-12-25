# Cost Reduction Plan

**Category:** Business

## Purpose

Cut costs without cutting the thing customers pay for.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a cost-reduction plan for [BUSINESS] needing to save [TARGET_SAVING] over [PERIOD]. Current cost breakdown: [COSTS]. Categorise cuts as stop, renegotiate, automate, or do differently; estimate saving and risk for each; protect anything customers directly experience; and sequence quick wins before structural changes.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A categorised savings plan with risk per cut and sequencing.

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
| `[BUSINESS]` | the operation |
| `[TARGET_SAVING]` | amount or percentage |
| `[PERIOD]` | time allowed |
| `[COSTS]` | main expense lines |

## Expected output

A categorised savings plan with risk per cut and sequencing.

## Tips and variants

- Cutting support and quality is borrowing from future revenue.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
