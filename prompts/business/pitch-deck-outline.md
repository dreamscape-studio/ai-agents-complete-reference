# Pitch Deck Outline

**Category:** Business

## Purpose

Structure a pitch that answers investor questions in order.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Outline a pitch deck of [SLIDE_COUNT] slides for [VENTURE] seeking [ASK] from [AUDIENCE]. For each slide: headline as a claim (not a topic), the one visual or number that proves it, and the toughest question it invites with my answer. End with use of funds and milestones the money buys.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A slide-by-slide outline with claim headlines and tough questions rehearsed.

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
| `[SLIDE_COUNT]` | usually 10-14 |
| `[VENTURE]` | the company and traction so far |
| `[ASK]` | amount and purpose |
| `[AUDIENCE]` | investor type |

## Expected output

A slide-by-slide outline with claim headlines and tough questions rehearsed.

## Tips and variants

- Headlines that are claims force the deck to argue, not describe.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
