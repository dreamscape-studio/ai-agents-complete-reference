---
name: energy-ev-charging-load-planning
description: Plan EV charging capacity for a home, workplace, or small fleet without overloading supply.
license: MIT
---

# Energy EV Charging Load Planning

Category: industries-deep / energy

## When to use
Use when the task is to plan EV charging capacity for a home, workplace, or small fleet without overloading supply and a structured, evidence-based charging load plan with managed-charging schedule is needed before deciding next steps.

## Inputs
- recent utility bills or meter data
- vehicle count and daily distances
- supply capacity and spare headroom
- dwell times by location

## Steps
1. Collect and date-check vehicle count and daily distances and supply capacity and spare headroom; list missing or stale items explicitly instead of assuming them.
2. Map the current state against peak kW added and kWh per vehicle per day, separating measured values from estimates and naming the source of each.
3. Build the charging load plan with managed-charging schedule section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against unmanaged simultaneous charging tripping the main supply; record what would change the conclusion, and by how much.
5. Review the charging load plan with managed-charging schedule with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final charging load plan with managed-charging schedule summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Charging load plan with managed-charging schedule with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: peak kW added and kWh per vehicle per day.

## Limits and pitfalls
Planning and analysis only. Electrical, gas, roofing, and structural work must be designed and signed off by licensed professionals under local code; never instruct work on live equipment. Specific pitfall: unmanaged simultaneous charging tripping the main supply.
