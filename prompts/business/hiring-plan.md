# Hiring Plan

**Category:** Business

## Purpose

Plan who to hire, in what order, and why now.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a hiring plan for [TEAM_OR_COMPANY] over [PERIOD]. Current gaps: [GAPS]. Budget: [BUDGET]. For each role: why now, must-have versus trainable skills, how success is measured at 90 days, interview process, and the cost of delaying. Sequence the roles and name the one hire that unlocks the others.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A sequenced hiring plan with 90-day success measures per role.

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
| `[TEAM_OR_COMPANY]` | the organisation |
| `[PERIOD]` | planning horizon |
| `[GAPS]` | missing capabilities |
| `[BUDGET]` | salary budget available |

## Expected output

A sequenced hiring plan with 90-day success measures per role.

## Tips and variants

- Write the 90-day outcomes before the job advert; they define the role.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
