---
name: logistics-demand-forecast-accuracy-review
description: Review forecast accuracy by horizon and bias to improve planning inputs.
license: MIT
---

# Logistics Demand Forecast Accuracy Review

Category: industries-deep / logistics

## When to use
Use when the task is to review forecast accuracy by horizon and bias to improve planning inputs and a structured, evidence-based forecast accuracy review is needed before deciding next steps.

## Inputs
- SKU, order, and shipment history
- forecasts by period and horizon
- actual demand
- promotion and event flags

## Steps
1. Collect and date-check forecasts by period and horizon and actual demand; list missing or stale items explicitly instead of assuming them.
2. Map the current state against mean absolute percentage error and bias by horizon, separating measured values from estimates and naming the source of each.
3. Build the forecast accuracy review section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against judging forecasts only at the horizon nobody plans on; record what would change the conclusion, and by how much.
5. Review the forecast accuracy review with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final forecast accuracy review summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Forecast accuracy review with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: mean absolute percentage error and bias by horizon.

## Limits and pitfalls
Operations planning only. Customs, export-control, dangerous-goods, and carrier-liability rules are jurisdiction-specific: confirm declarations and classifications with a licensed broker or the carrier before shipping. Specific pitfall: judging forecasts only at the horizon nobody plans on.
