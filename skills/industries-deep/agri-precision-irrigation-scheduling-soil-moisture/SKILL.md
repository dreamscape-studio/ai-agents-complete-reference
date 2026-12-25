---
name: agri-precision-irrigation-scheduling-soil-moisture
description: Schedule irrigation from soil-moisture readings, crop stage, and water allocation.
license: MIT
---

# Agri Precision Irrigation Scheduling Soil Moisture

Category: industries-deep / precision-agriculture

## When to use
Use when the task is to schedule irrigation from soil-moisture readings, crop stage, and water allocation and a structured, evidence-based irrigation schedule with trigger thresholds is needed before deciding next steps.

## Inputs
- field boundaries and last season's records
- soil-moisture sensor data
- crop coefficients by stage
- water allocation and pump capacity

## Steps
1. Collect and date-check soil-moisture sensor data and crop coefficients by stage; list missing or stale items explicitly instead of assuming them.
2. Map the current state against millimetres applied versus crop demand, separating measured values from estimates and naming the source of each.
3. Build the irrigation schedule with trigger thresholds section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against irrigating by calendar while sensors show full profile; record what would change the conclusion, and by how much.
5. Review the irrigation schedule with trigger thresholds with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final irrigation schedule with trigger thresholds summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Irrigation schedule with trigger thresholds with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: millimetres applied versus crop demand.

## Limits and pitfalls
Decision support only. Pesticide, fertilizer, veterinary, and irrigation-water decisions must follow product labels, local regulation, and qualified agronomy/veterinary advice for the specific field or herd. Specific pitfall: irrigating by calendar while sensors show full profile.
