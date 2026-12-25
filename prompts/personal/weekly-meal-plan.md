# Weekly Meal Plan

**Category:** Personal

## Purpose

Plan a week of meals that fit budget, time, and taste.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan [DAYS] days of meals for [PEOPLE] with budget [BUDGET], cooking time limit [TIME_LIMIT] on weekdays, dietary needs [DIETARY], and dislikes [DISLIKES]. Reuse ingredients across meals to cut waste, include two leftover-friendly dinners, a consolidated shopping list by category, and prep steps for the busiest day.

How to work:
1. Fit the plan to real time, budget, energy, and household constraints.
2. Give concrete steps, quantities, and timings, not general advice.
3. Flag safety issues and anything needing a qualified professional.

Output format:
A meal plan with shopping list and waste-saving reuse.

Quality checks before you finish:
- The plan survives a tired, busy week, not only a motivated one.
- Costs and effort are estimated honestly.
- There is a simple way to track whether it is working.

Constraints:
- General information only where health, finance, or safety is concerned; professional advice governs personal decisions.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[DAYS]` | number of days |
| `[PEOPLE]` | who is eating |
| `[BUDGET]` | weekly food budget |
| `[TIME_LIMIT]` | weekday cooking time |
| `[DIETARY]` | restrictions or goals |
| `[DISLIKES]` | foods to avoid |

## Expected output

A meal plan with shopping list and waste-saving reuse.

## Tips and variants

- Plan around the busiest day first; easy days take care of themselves.
- Variant: ask for the minimum viable version first, then the fuller version once the habit or system sticks.
