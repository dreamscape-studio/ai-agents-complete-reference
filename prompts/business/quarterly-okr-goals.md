# Quarterly OKR Goals

**Category:** Business

## Purpose

Set objectives with key results that can fail honestly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Draft OKRs for [TEAM] for [QUARTER] given priorities [PRIORITIES] and constraints [CONSTRAINTS]. Three objectives maximum, each with three measurable key results that have baselines and targets. Mark which key results are commitments versus stretches, and name work we will explicitly not do this quarter.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
Focused OKRs with baselines, targets, and an explicit not-doing list.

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
| `[TEAM]` | the team |
| `[QUARTER]` | the period |
| `[PRIORITIES]` | strategic priorities |
| `[CONSTRAINTS]` | people, budget, dependencies |

## Expected output

Focused OKRs with baselines, targets, and an explicit not-doing list.

## Tips and variants

- If a key result cannot fail, it is a task, not a result.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
