---
name: manufacturing-production-scheduling-heuristics
description: "Choose scheduling rules for mixed orders: due dates, setups, and bottleneck protection."
license: MIT
---

# Manufacturing Production Scheduling Heuristics

Category: industries-deep / manufacturing

## When to use
Use when the task is to choose scheduling rules for mixed orders: due dates, setups, and bottleneck protection and a structured, evidence-based production schedule with rule rationale is needed before deciding next steps.

## Inputs
- recent production counts with timestamps
- open orders with due dates
- setup matrix between products
- bottleneck capacity by day

## Steps
1. Inventory open orders with due dates, setup matrix between products, and bottleneck capacity by day; mark each item verified, unverified, or missing with the date checked.
2. Baseline on-time delivery and setup hours per week over a stated period with its denominator, so later improvement claims are measurable.
3. Write the production schedule with rule rationale as a checklist plus worked example, so a newcomer can execute it without tribal knowledge.
4. Walk the failure path for schedules that optimize setup while starving urgent orders: who notices first, what they do in the first hour, and who they escalate to.
5. Get a second pair of eyes on the production schedule with rule rationale specifically for arithmetic, dates, names, and jurisdiction-specific rules.
6. Close with a one-page summary of decisions, open items, owners, and the next review date; archive superseded versions.

## Outputs
Production schedule with rule rationale with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: on-time delivery and setup hours per week.

## Limits and pitfalls
Process-improvement support only. Machine guarding, lockout/tagout, pressure equipment, and product-safety decisions stay with qualified engineers and the site safety system; trial changes under change control. Specific pitfall: schedules that optimize setup while starving urgent orders.
