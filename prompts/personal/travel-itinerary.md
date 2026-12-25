# Travel Itinerary Planner

**Category:** Personal

## Purpose

Plan a trip balancing sights, rest, and budget.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan a [DAYS]-day trip to [DESTINATION] for [TRAVELLERS] with budget [BUDGET] and interests [INTERESTS]. Pace preference: [PACE]. Give day-by-day plans with neighbourhood logic to minimise transit, must-book items with lead times, food areas to explore, one rest buffer, rainy-day alternatives, and a packing and documents checklist. Flag tourist traps to skip.

How to work:
1. Fit the plan to real time, budget, energy, and household constraints.
2. Give concrete steps, quantities, and timings, not general advice.
3. Flag safety issues and anything needing a qualified professional.

Output format:
A day-by-day itinerary with booking alerts and buffers.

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
| `[DAYS]` | trip length |
| `[DESTINATION]` | where |
| `[TRAVELLERS]` | who goes |
| `[BUDGET]` | total budget |
| `[INTERESTS]` | priorities |
| `[PACE]` | packed or relaxed |

## Expected output

A day-by-day itinerary with booking alerts and buffers.

## Tips and variants

- Cluster sights by neighbourhood; transit time is the hidden itinerary killer.
- Variant: ask for the minimum viable version first, then the fuller version once the habit or system sticks.
