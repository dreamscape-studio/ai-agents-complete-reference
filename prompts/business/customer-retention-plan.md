# Customer Retention Plan

**Category:** Business

## Purpose

Keep customers by fixing why they leave.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a retention plan for [BUSINESS] whose customers churn mainly because [CHURN_REASONS]. Current retention: [CURRENT_RATE]. Cover early warning signals, onboarding fixes, check-in rhythm, save offers that do not train discount-seeking, win-back approach, and the metric to watch weekly. Prioritise by impact versus effort.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A prioritised retention plan with warning signals and weekly metric.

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
| `[BUSINESS]` | the business |
| `[CHURN_REASONS]` | known reasons customers leave |
| `[CURRENT_RATE]` | retention or churn figure |

## Expected output

A prioritised retention plan with warning signals and weekly metric.

## Tips and variants

- Interview five churned customers before building anything.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
