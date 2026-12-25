# Lean Canvas

**Category:** Business

## Purpose

Compress a business model onto one testable page.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Fill a lean canvas for [BUSINESS_IDEA]: problem, customer segments, unique value proposition, solution, channels, revenue streams, cost structure, key metrics, and unfair advantage. For each box give the riskiest assumption and a cheap test for it. Be specific; no box may contain a slogan instead of a fact or hypothesis. Intended customers: [CUSTOMERS].

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A nine-box canvas where each box carries a testable assumption.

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
| `[BUSINESS_IDEA]` | the venture in one or two sentences |
| `[CUSTOMERS]` | who it serves first |

## Expected output

A nine-box canvas where each box carries a testable assumption.

## Tips and variants

- If the unfair advantage box is empty, say so; that is useful information.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
