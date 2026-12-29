---
name: logistics-cross-dock-flow-design
description: "Design cross-dock flow: inbound doors, sort lanes, outbound waves, and exception handling."
license: MIT
---

# Logistics Cross Dock Flow Design

Category: industries-deep / logistics

## When to use
Use when the task is to design cross-dock flow: inbound doors, sort lanes, outbound waves, and exception handling and a structured, evidence-based cross-dock flow design is needed before deciding next steps.

## Inputs
- SKU, order, and shipment history
- inbound volume by hour
- outbound departure schedule
- floor space and door count

## Steps
1. Collect and date-check inbound volume by hour and outbound departure schedule; list missing or stale items explicitly instead of assuming them.
2. Map the current state against dock-to-stock or dock-to-door hours, separating measured values from estimates and naming the source of each.
3. Build the cross-dock flow design section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against designs that collapse when one inbound truck is late; record what would change the conclusion, and by how much.
5. Review the cross-dock flow design with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final cross-dock flow design summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Cross-dock flow design with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: dock-to-stock or dock-to-door hours.

## Limits and pitfalls
Operations planning only. Customs, export-control, dangerous-goods, and carrier-liability rules are jurisdiction-specific: confirm declarations and classifications with a licensed broker or the carrier before shipping. Specific pitfall: designs that collapse when one inbound truck is late.
