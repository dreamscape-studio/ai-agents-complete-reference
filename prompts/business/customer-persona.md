# Customer Persona From Evidence

**Category:** Business

## Purpose

Build a persona from behaviour, not demographics alone.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a customer persona for [OFFER] using what I know: [EVIDENCE]. Include the job they hire the product for, triggers that start their search, objections, where they look for advice, what they tried before, and a quote in their words. Mark clearly which parts are evidence and which are guesses to validate.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A behaviour-based persona with evidence and guesses separated.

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
| `[EVIDENCE]` | interviews, reviews, support tickets, sales notes |

## Expected output

A behaviour-based persona with evidence and guesses separated.

## Tips and variants

- A persona without a trigger event cannot guide marketing timing.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
