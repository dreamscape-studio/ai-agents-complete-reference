---
name: manufacturing-bill-of-materials-cleanup
description: "Clean a bill of materials: duplicates, phantom parts, units, and revision mismatches."
license: MIT
---

# Manufacturing Bill Of Materials Cleanup

Category: industries-deep / manufacturing

## When to use
Use when the task is to clean a bill of materials: duplicates, phantom parts, units, and revision mismatches and a structured, evidence-based BOM cleanup register with corrections is needed before deciding next steps.

## Inputs
- recent production counts with timestamps
- BOM export with revisions
- inventory and usage data
- engineering change log

## Steps
1. Collect and date-check BOM export with revisions and inventory and usage data; list missing or stale items explicitly instead of assuming them.
2. Map the current state against BOM lines corrected and obsolete parts removed, separating measured values from estimates and naming the source of each.
3. Build the BOM cleanup register with corrections section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against deleting parts still used in service or spares; record what would change the conclusion, and by how much.
5. Review the BOM cleanup register with corrections with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final BOM cleanup register with corrections summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
BOM cleanup register with corrections with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: BOM lines corrected and obsolete parts removed.

## Limits and pitfalls
Process-improvement support only. Machine guarding, lockout/tagout, pressure equipment, and product-safety decisions stay with qualified engineers and the site safety system; trial changes under change control. Specific pitfall: deleting parts still used in service or spares.
