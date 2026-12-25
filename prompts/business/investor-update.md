# Investor Update

**Category:** Business

## Purpose

Write an update investors actually read and act on.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft an investor update for [COMPANY] covering [PERIOD]. Metrics: [METRICS]. Wins: [WINS]. Problems: [PROBLEMS]. Asks: [ASKS]. Structure: headline summary, metrics table with change since last update, what we learned, honest problems with plans, and specific asks with names or types of help. No vanity metrics without context.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A scannable update with honest problems and specific asks.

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
| `[COMPANY]` | company name and stage |
| `[PERIOD]` | month or quarter |
| `[METRICS]` | key numbers |
| `[WINS]` | real progress |
| `[PROBLEMS]` | current difficulties |
| `[ASKS]` | help needed |

## Expected output

A scannable update with honest problems and specific asks.

## Tips and variants

- Specific asks get answered; keep me in mind never does.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
