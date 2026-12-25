# Packing List Generator

**Category:** Personal

## Purpose

Pack exactly what the trip needs, nothing more.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a packing list for [DAYS] days in [DESTINATION] in [SEASON], activities [ACTIVITIES], luggage limit [LUGGAGE]. Organise by category, suggest mix-and-match clothing counts, toiletries and medication reminders, documents and money, electronics and chargers, and a carry-on essentials set in case checked baggage is delayed. Note items to buy there instead of packing.

How to work:
1. Fit the plan to real time, budget, energy, and household constraints.
2. Give concrete steps, quantities, and timings, not general advice.
3. Flag safety issues and anything needing a qualified professional.

Output format:
A categorised packing list with carry-on essentials.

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
| `[SEASON]` | weather expected |
| `[ACTIVITIES]` | planned activities |
| `[LUGGAGE]` | bag constraints |

## Expected output

A categorised packing list with carry-on essentials.

## Tips and variants

- Lay out outfits, then remove a third; travellers overpack clothes most.
- Variant: ask for the minimum viable version first, then the fuller version once the habit or system sticks.
