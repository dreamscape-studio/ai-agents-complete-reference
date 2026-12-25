---
name: manufacturing-bill-of-materials-accuracy
description: Audit bills of materials against drawings, production usage, and purchasing.
license: MIT
---

# Bill of Materials Accuracy Audit

Category: professions / manufacturing

## When to use
Material shortages or excess stock suggest BOM errors.

## Inputs
- BOM data
- drawings
- usage and scrap records

## Steps
1. Compare BOM lines to current drawing revisions and engineering changes
2. Check units of measure, scrap factors, and phantom assemblies for costing errors
3. Verify purchased parts match approved suppliers and specifications
4. Observe one build and record actual usage against BOM quantities
5. Route corrections through engineering change control, not informal edits
6. Re-audit high-value and high-scrap BOMs quarterly

## Outputs
BOM audit report with change requests.

## Limits and pitfalls
Uncontrolled BOM changes break traceability, costing, and regulatory compliance.
