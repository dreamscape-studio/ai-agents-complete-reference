---
name: logistics-inventory-cycle-counting
description: Run cycle counts that find and fix stock-record errors without a full stocktake.
license: MIT
---

# Inventory Cycle Counting

Category: professions / logistics

## When to use
Stock accuracy is doubted or a full count is impractical.

## Inputs
- Stock records
- ABC classification
- movement history

## Steps
1. Count A-lines frequently, B-lines quarterly, C-lines rarely, on a rolling schedule
2. Freeze movements in the counted location during the count and record the freeze time
3. Count blind where possible: counter sees location, not system quantity
4. Investigate variances for receiving, picking, and unit-of-measure causes before adjusting
5. Adjust records only with approval and a reason code, keeping the audit trail
6. Report accuracy by zone and cause monthly to target process fixes

## Outputs
Cycle-count schedule, variance investigations, and accuracy report.

## Limits and pitfalls
Adjustments without investigation hide theft and process failure; every write-off needs a reason and an approver.
