---
name: excel-to-table-conversion
description: "Use when: Spreadsheet with merged cells/formatting must become tidy data."
license: MIT
---

# Excel To Table Conversion

## When to use

Spreadsheet with merged cells/formatting must become tidy data.

## Inputs

Workbook; sheet inventory; intended grain.

## Steps

1. Inventory sheets; identify data vs presentation sheets
2. Unmerge cells and fill or flag resulting gaps deliberately
3. Locate true header row below titles/blank rows
4. Convert formulas to values; record formula logic separately
5. Validate totals against spreadsheet's own summary cells

## Output

Tidy tables per sheet with reconciliation to source totals.

## Quality checks

- Totals reconcile
- merged-cell handling documented
- formulas captured

## Limits

Formatting is not data; color-coded meaning must be extracted explicitly.
