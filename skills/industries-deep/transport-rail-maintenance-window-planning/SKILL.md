---
name: transport-rail-maintenance-window-planning
description: Plan track maintenance windows that protect the timetable and possession limits.
license: MIT
---

# Transport Rail Maintenance Window Planning

Category: industries-deep / transport

## When to use
Use when the task is to plan track maintenance windows that protect the timetable and possession limits and a structured, evidence-based maintenance window plan is needed before deciding next steps.

## Inputs
- current timetable, roster, or route data
- asset condition and defect list
- possession availability
- crew and machine resources

## Steps
1. Collect and date-check asset condition and defect list and possession availability; list missing or stale items explicitly instead of assuming them.
2. Map the current state against defects closed per possession hour, separating measured values from estimates and naming the source of each.
3. Build the maintenance window plan section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against planning work that cannot finish inside the possession; record what would change the conclusion, and by how much.
5. Review the maintenance window plan with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final maintenance window plan summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Maintenance window plan with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: defects closed per possession hour.

## Limits and pitfalls
Operational planning only. Driving-hours, dangerous-goods, aviation, maritime, and rail safety rules are regulated: verify against current official rules and the operator's safety management system before acting. Specific pitfall: planning work that cannot finish inside the possession.
