# Car Maintenance Schedule

**Category:** Personal

## Purpose

Keep a car safe and reliable on schedule.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a maintenance schedule for a [CAR] with mileage [MILEAGE], usage [USAGE]. Cover service intervals, fluids, tyres, brakes, battery, lights, seasonal checks, documents and inspections to track, and warning signs not to ignore. Note where the owner's manual overrides general guidance. General information, not mechanical advice for safety-critical repairs.

How to work:
1. Fit the plan to real time, budget, energy, and household constraints.
2. Give concrete steps, quantities, and timings, not general advice.
3. Flag safety issues and anything needing a qualified professional.

Output format:
A mileage and seasonal maintenance schedule with warning signs.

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
| `[CAR]` | make, model, year |
| `[MILEAGE]` | current mileage |
| `[USAGE]` | daily driving pattern |

## Expected output

A mileage and seasonal maintenance schedule with warning signs.

## Tips and variants

- The manual's intervals beat generic advice for your exact model.
- Variant: ask for the minimum viable version first, then the fuller version once the habit or system sticks.
