---
name: logistics-warehouse-slotting-optimization
description: Slot warehouse products by velocity, cube, and pick ergonomics to cut travel.
license: MIT
---

# Logistics Warehouse Slotting Optimization

Category: industries-deep / logistics

## When to use
Use when the task is to slot warehouse products by velocity, cube, and pick ergonomics to cut travel and a structured, evidence-based slotting plan with move list is needed before deciding next steps.

## Inputs
- SKU, order, and shipment history
- pick history by SKU
- SKU dimensions and weight
- location map with capacities

## Steps
1. Collect and date-check pick history by SKU and SKU dimensions and weight; list missing or stale items explicitly instead of assuming them.
2. Map the current state against pick travel metres per order, separating measured values from estimates and naming the source of each.
3. Build the slotting plan with move list section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against slotting on velocity while ignoring cube and replenishment; record what would change the conclusion, and by how much.
5. Review the slotting plan with move list with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final slotting plan with move list summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Slotting plan with move list with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: pick travel metres per order.

## Limits and pitfalls
Operations planning only. Customs, export-control, dangerous-goods, and carrier-liability rules are jurisdiction-specific: confirm declarations and classifications with a licensed broker or the carrier before shipping. Specific pitfall: slotting on velocity while ignoring cube and replenishment.
