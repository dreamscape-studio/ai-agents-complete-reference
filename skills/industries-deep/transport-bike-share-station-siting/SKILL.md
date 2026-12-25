---
name: transport-bike-share-station-siting
description: Site bike-share stations on demand, rebalancing cost, and safe street space.
license: MIT
---

# Transport Bike Share Station Siting

Category: industries-deep / transport

## When to use
Use when the task is to site bike-share stations on demand, rebalancing cost, and safe street space and a structured, evidence-based station siting plan with dock counts is needed before deciding next steps.

## Inputs
- current timetable, roster, or route data
- trip origins and destinations
- transit stops and land uses
- street space and permissions

## Steps
1. Collect and date-check trip origins and destinations and transit stops and land uses; list missing or stale items explicitly instead of assuming them.
2. Map the current state against trips per dock per day, separating measured values from estimates and naming the source of each.
3. Build the station siting plan with dock counts section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against stations that empty every morning with no rebalancing budget; record what would change the conclusion, and by how much.
5. Review the station siting plan with dock counts with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final station siting plan with dock counts summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Station siting plan with dock counts with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: trips per dock per day.

## Limits and pitfalls
Operational planning only. Driving-hours, dangerous-goods, aviation, maritime, and rail safety rules are regulated: verify against current official rules and the operator's safety management system before acting. Specific pitfall: stations that empty every morning with no rebalancing budget.
