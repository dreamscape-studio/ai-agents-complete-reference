---
name: manufacturing-line-balancing-study
description: Balance a production line's stations to takt time and expose the constraint station.
license: MIT
---

# Manufacturing Line Balancing Study

Category: industries-deep / manufacturing

## When to use
Use when the task is to balance a production line's stations to takt time and expose the constraint station and a structured, evidence-based line balancing study with station loads is needed before deciding next steps.

## Inputs
- recent production counts with timestamps
- task times by station
- demand and available minutes
- operator skill matrix

## Steps
1. Collect and date-check task times by station and demand and available minutes; list missing or stale items explicitly instead of assuming them.
2. Map the current state against takt time versus slowest station cycle, separating measured values from estimates and naming the source of each.
3. Build the line balancing study with station loads section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against balancing on average times while variation starves the line; record what would change the conclusion, and by how much.
5. Review the line balancing study with station loads with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final line balancing study with station loads summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Line balancing study with station loads with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: takt time versus slowest station cycle.

## Limits and pitfalls
Process-improvement support only. Machine guarding, lockout/tagout, pressure equipment, and product-safety decisions stay with qualified engineers and the site safety system; trial changes under change control. Specific pitfall: balancing on average times while variation starves the line.
