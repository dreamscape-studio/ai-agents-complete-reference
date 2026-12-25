# Negotiation Preparation

**Category:** Business

## Purpose

Prepare interests, alternatives, and trades before negotiating.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Prepare me to negotiate [DEAL] with [COUNTERPARTY]. My goals: [MY_GOALS]. Their likely goals: [THEIR_GOALS]. My best alternative if no deal: [ALTERNATIVE]. Give opening position, target, walk-away point, concessions I can trade (cheap to me, valuable to them), questions to ask, and phrases for the hardest moments.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A negotiation brief with positions, trades, questions, and scripts.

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
| `[DEAL]` | what is being negotiated |
| `[COUNTERPARTY]` | who is across the table |
| `[MY_GOALS]` | what you need |
| `[THEIR_GOALS]` | what they probably need |
| `[ALTERNATIVE]` | your option if talks fail |

## Expected output

A negotiation brief with positions, trades, questions, and scripts.

## Tips and variants

- Never concede without trading; free concessions invite more demands.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
