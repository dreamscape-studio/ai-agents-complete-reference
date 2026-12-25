---
name: transport-fleet-route-optimization
description: Optimize delivery or service routes on time windows, capacity, and driver hours.
license: MIT
---

# Transport Fleet Route Optimization

Category: industries-deep / transport

## When to use
Use when the task is to optimize delivery or service routes on time windows, capacity, and driver hours and a structured, evidence-based optimized route plan with stop sequence is needed before deciding next steps.

## Inputs
- current timetable, roster, or route data
- stop list with time windows
- vehicle capacities
- depot location and shift limits

## Steps
1. Collect and date-check stop list with time windows and vehicle capacities; list missing or stale items explicitly instead of assuming them.
2. Map the current state against kilometres and driver hours per route, separating measured values from estimates and naming the source of each.
3. Build the optimized route plan with stop sequence section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against routes that look short but break time windows or break rules; record what would change the conclusion, and by how much.
5. Review the optimized route plan with stop sequence with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final optimized route plan with stop sequence summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Optimized route plan with stop sequence with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: kilometres and driver hours per route.

## Limits and pitfalls
Operational planning only. Driving-hours, dangerous-goods, aviation, maritime, and rail safety rules are regulated: verify against current official rules and the operator's safety management system before acting. Specific pitfall: routes that look short but break time windows or break rules.
