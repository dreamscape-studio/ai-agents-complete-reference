---
name: manufacturing-incoming-inspection-sampling
description: Design incoming inspection sampling by risk, history, and measurable characteristics.
license: MIT
---

# Manufacturing Incoming Inspection Sampling

Category: industries-deep / manufacturing

## When to use
Use when the task is to design incoming inspection sampling by risk, history, and measurable characteristics and a structured, evidence-based sampling plan with acceptance rules is needed before deciding next steps.

## Inputs
- recent production counts with timestamps
- supplier defect history
- critical characteristics list
- inspection capacity

## Steps
1. Collect and date-check supplier defect history and critical characteristics list; list missing or stale items explicitly instead of assuming them.
2. Map the current state against inspection hours per lot and escapes, separating measured values from estimates and naming the source of each.
3. Build the sampling plan with acceptance rules section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against sampling plans copied from a table nobody understands; record what would change the conclusion, and by how much.
5. Review the sampling plan with acceptance rules with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final sampling plan with acceptance rules summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Sampling plan with acceptance rules with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: inspection hours per lot and escapes.

## Limits and pitfalls
Process-improvement support only. Machine guarding, lockout/tagout, pressure equipment, and product-safety decisions stay with qualified engineers and the site safety system; trial changes under change control. Specific pitfall: sampling plans copied from a table nobody understands.
