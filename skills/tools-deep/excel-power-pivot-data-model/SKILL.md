---
name: excel-power-pivot-data-model
description: "Use when: a Power Pivot data model with relationships and DAX measures."
license: MIT
---

# Excel Power Pivot Data Model

Category: spreadsheets

## When to use

Reach for this skill when the work calls for a Power Pivot data model with relationships and DAX measures. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Raw source table or export, untouched
- Field definitions, period, and units
- The decision the workbook must support and its audience

## Steps

1. State the question this workbook must answer and freeze a copy of the raw source data before touching formulas.
2. Build the core around a Power Pivot data model with relationships and DAX measures, keeping inputs, calculations, and presentation on separate sheets.
3. Replace hard-coded constants with named cells or ranges so every assumption is visible and auditable.
4. Add check cells proving measure totals reconcile with a flat pivot of the same data; make any failure visually loud with conditional formatting.
5. Test edge cases: blanks, duplicates, text stored as numbers, and out-of-period rows.
6. Document refresh steps and assumption owners on a cover sheet before sharing the file.

## Outputs

- Working workbook with separated input/calc/output sheets
- Check cells that pass on the supplied data
- Cover sheet with assumptions and refresh steps

## Limits

- Volatile functions and whole-column references slow large workbooks; bound every range.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
