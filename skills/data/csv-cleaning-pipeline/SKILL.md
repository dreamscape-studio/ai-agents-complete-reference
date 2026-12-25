---
name: csv-cleaning-pipeline
description: "Use when: Messy CSV must become analysis-ready without silent data loss."
license: MIT
---

# CSV Cleaning Pipeline

## When to use

Messy CSV must become analysis-ready without silent data loss.

## Inputs

Raw CSV; expected schema; source system quirks.

## Steps

1. Profile first: rows, columns, types, null rates, encoding
2. Fix encoding and delimiter detection before parsing values
3. Standardize headers: trim, case, duplicate names
4. Coerce types with error capture, not silent nulls
5. Log every dropped/altered row with reason

## Output

Clean CSV plus cleaning log and rejected-rows file.

## Quality checks

- Row count reconciled in/out/rejected
- types validated
- log complete

## Limits

Never edit the raw file in place; keep original immutable.
