---
name: spreadsheet-formula-audit
description: "Use when: Critical spreadsheet formulas may contain errors driving decisions."
license: MIT
---

# Spreadsheet Formula Audit

## When to use

Critical spreadsheet formulas may contain errors driving decisions.

## Inputs

Workbook; decision use; expected results.

## Steps

1. Trace precedents/dependents of key outputs
2. Hunt hard-coded numbers inside formulas
3. Check range boundaries for off-by-one and missed rows
4. Test edge inputs: zero, blank, negative
5. Document assumptions and version the workbook

## Output

Formula audit with edge-case tests.

## Quality checks

- Hard-codes flagged
- ranges verified
- assumptions documented

## Limits

Spreadsheet with no tests but board-level decisions.
