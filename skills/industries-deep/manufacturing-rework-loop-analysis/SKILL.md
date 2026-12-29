---
name: manufacturing-rework-loop-analysis
description: "Analyse rework loops: where units cycle, what it costs, and how to break the loop."
license: MIT
---

# Manufacturing Rework Loop Analysis

Category: industries-deep / manufacturing

## When to use
Use when the task is to analyse rework loops: where units cycle, what it costs, and how to break the loop and a structured, evidence-based rework loop analysis is needed before deciding next steps.

## Inputs
- recent production counts with timestamps
- rework tickets with reasons
- loop counts per unit
- labour and delay cost rates

## Steps
1. Collect and date-check rework tickets with reasons and loop counts per unit; list missing or stale items explicitly instead of assuming them.
2. Map the current state against rework hours per 100 units and repeat-loop share, separating measured values from estimates and naming the source of each.
3. Build the rework loop analysis section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against hiding rework inside standard labour hours; record what would change the conclusion, and by how much.
5. Review the rework loop analysis with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final rework loop analysis summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Rework loop analysis with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: rework hours per 100 units and repeat-loop share.

## Limits and pitfalls
Process-improvement support only. Machine guarding, lockout/tagout, pressure equipment, and product-safety decisions stay with qualified engineers and the site safety system; trial changes under change control. Specific pitfall: hiding rework inside standard labour hours.
