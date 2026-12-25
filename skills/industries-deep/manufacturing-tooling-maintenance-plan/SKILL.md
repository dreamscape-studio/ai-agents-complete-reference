---
name: manufacturing-tooling-maintenance-plan
description: Plan tooling maintenance by shot count, wear evidence, and spare-tool readiness.
license: MIT
---

# Manufacturing Tooling Maintenance Plan

Category: industries-deep / manufacturing

## When to use
Use when the task is to plan tooling maintenance by shot count, wear evidence, and spare-tool readiness and a structured, evidence-based tooling maintenance schedule is needed before deciding next steps.

## Inputs
- recent production counts with timestamps
- tool inventory with shot counts
- wear and repair history
- spare tool availability

## Steps
1. Collect and date-check tool inventory with shot counts and wear and repair history; list missing or stale items explicitly instead of assuming them.
2. Map the current state against unplanned tool stops per month, separating measured values from estimates and naming the source of each.
3. Build the tooling maintenance schedule section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against running tools to failure on the highest-volume product; record what would change the conclusion, and by how much.
5. Review the tooling maintenance schedule with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final tooling maintenance schedule summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Tooling maintenance schedule with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: unplanned tool stops per month.

## Limits and pitfalls
Process-improvement support only. Machine guarding, lockout/tagout, pressure equipment, and product-safety decisions stay with qualified engineers and the site safety system; trial changes under change control. Specific pitfall: running tools to failure on the highest-volume product.
