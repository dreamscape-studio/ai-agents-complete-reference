# Grocery List From Meals

**Category:** Personal

## Purpose

Turn meal ideas into an organised, no-waste list.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn these meals into a grocery list: [MEALS]. Servings: [SERVINGS]. Pantry staples I already have: [PANTRY]. Consolidate quantities, group by store section, flag perishables to buy last or use first, suggest substitutions for expensive items, and note anything likely to be wasted with a use for it.

How to work:
1. Fit the plan to real time, budget, energy, and household constraints.
2. Give concrete steps, quantities, and timings, not general advice.
3. Flag safety issues and anything needing a qualified professional.

Output format:
A consolidated, section-grouped list with waste warnings.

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
| `[MEALS]` | planned dishes |
| `[SERVINGS]` | people fed |
| `[PANTRY]` | existing staples |

## Expected output

A consolidated, section-grouped list with waste warnings.

## Tips and variants

- Quantities consolidated prevent buying three half-used bunches of herbs.
- Variant: ask for the minimum viable version first, then the fuller version once the habit or system sticks.
