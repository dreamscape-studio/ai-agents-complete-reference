---
name: transport-freight-mode-choice-analysis
description: Compare road, rail, sea, and air for a freight lane on cost, time, and emissions.
license: MIT
---

# Transport Freight Mode Choice Analysis

Category: industries-deep / transport

## When to use
Use when the task is to compare road, rail, sea, and air for a freight lane on cost, time, and emissions and a structured, evidence-based mode-choice comparison for the lane is needed before deciding next steps.

## Inputs
- current timetable, roster, or route data
- lane volumes and shipment sizes
- service-level requirement
- rate quotes by mode

## Steps
1. Collect and date-check lane volumes and shipment sizes and service-level requirement; list missing or stale items explicitly instead of assuming them.
2. Map the current state against cost and CO2e per tonne-kilometre by mode, separating measured values from estimates and naming the source of each.
3. Build the mode-choice comparison for the lane section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against choosing the cheapest mode that misses the delivery promise; record what would change the conclusion, and by how much.
5. Review the mode-choice comparison for the lane with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final mode-choice comparison for the lane summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Mode-choice comparison for the lane with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: cost and CO2e per tonne-kilometre by mode.

## Limits and pitfalls
Operational planning only. Driving-hours, dangerous-goods, aviation, maritime, and rail safety rules are regulated: verify against current official rules and the operator's safety management system before acting. Specific pitfall: choosing the cheapest mode that misses the delivery promise.
