# Go-To-Market Plan

**Category:** Business

## Purpose

Plan the first customers, not just the launch announcement.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a go-to-market plan for [OFFER] aimed at [FIRST_CUSTOMERS]. Budget: [BUDGET]. Cover positioning in one sentence, the first three channels in priority order with why, launch sequence over [PERIOD], the metric that proves each channel works, and what to stop doing if it does not.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A sequenced launch plan with proof metrics and stop rules.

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
| `[OFFER]` | what is launching |
| `[FIRST_CUSTOMERS]` | the narrow first segment |
| `[BUDGET]` | money and time available |
| `[PERIOD]` | launch window |

## Expected output

A sequenced launch plan with proof metrics and stop rules.

## Tips and variants

- Your first segment should be embarrassingly narrow and reachable by name.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
