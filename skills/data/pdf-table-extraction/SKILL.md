---
name: pdf-table-extraction
description: "Use when: Tables trapped in PDFs need extraction with accuracy checks."
license: MIT
---

# PDF Table Extraction

## When to use

Tables trapped in PDFs need extraction with accuracy checks.

## Inputs

PDFs; table layouts; expected totals.

## Steps

1. Classify PDFs: text-based vs scanned (OCR path)
2. Extract with layout-aware tool; inspect cell boundaries
3. Reconcile extracted totals against printed totals
4. Flag low-confidence cells for manual review
5. Keep page/region provenance per extracted table

## Output

Extracted tables with reconciliation and confidence flags.

## Quality checks

- Totals reconcile or gaps flagged
- provenance kept
- OCR confidence reviewed

## Limits

Extraction without reconciliation silently corrupts numbers.
