---
name: logistics-carrier-scorecard-review
description: Score carriers on cost, on-time performance, damage, and claims handling.
license: MIT
---

# Logistics Carrier Scorecard Review

Category: industries-deep / logistics

## When to use
Use when the task is to score carriers on cost, on-time performance, damage, and claims handling and a structured, evidence-based carrier scorecard with actions is needed before deciding next steps.

## Inputs
- SKU, order, and shipment history
- shipment history by carrier
- delivery timestamps
- damage and claim records

## Steps
1. Collect and date-check shipment history by carrier and delivery timestamps; list missing or stale items explicitly instead of assuming them.
2. Map the current state against on-time percentage and cost per shipment by carrier, separating measured values from estimates and naming the source of each.
3. Build the carrier scorecard with actions section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against cheapest carrier whose damage rate eats the saving; record what would change the conclusion, and by how much.
5. Review the carrier scorecard with actions with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final carrier scorecard with actions summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Carrier scorecard with actions with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: on-time percentage and cost per shipment by carrier.

## Limits and pitfalls
Operations planning only. Customs, export-control, dangerous-goods, and carrier-liability rules are jurisdiction-specific: confirm declarations and classifications with a licensed broker or the carrier before shipping. Specific pitfall: cheapest carrier whose damage rate eats the saving.
