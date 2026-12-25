---
name: manufacturing-factory-layout-flow-analysis
description: Analyse material and operator flow to cut travel, WIP, and crossing paths.
license: MIT
---

# Manufacturing Factory Layout Flow Analysis

Category: industries-deep / manufacturing

## When to use
Use when the task is to analyse material and operator flow to cut travel, WIP, and crossing paths and a structured, evidence-based layout flow analysis with spaghetti diagrams is needed before deciding next steps.

## Inputs
- recent production counts with timestamps
- layout drawing with scale
- product routings and volumes
- forklift and operator paths

## Steps
1. Collect and date-check layout drawing with scale and product routings and volumes; list missing or stale items explicitly instead of assuming them.
2. Map the current state against travel metres per unit and WIP between stations, separating measured values from estimates and naming the source of each.
3. Build the layout flow analysis with spaghetti diagrams section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against layouts optimized for one product that is being discontinued; record what would change the conclusion, and by how much.
5. Review the layout flow analysis with spaghetti diagrams with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final layout flow analysis with spaghetti diagrams summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Layout flow analysis with spaghetti diagrams with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: travel metres per unit and WIP between stations.

## Limits and pitfalls
Process-improvement support only. Machine guarding, lockout/tagout, pressure equipment, and product-safety decisions stay with qualified engineers and the site safety system; trial changes under change control. Specific pitfall: layouts optimized for one product that is being discontinued.
