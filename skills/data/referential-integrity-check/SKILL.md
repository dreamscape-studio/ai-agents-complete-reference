---
name: referential-integrity-check
description: "Use when: Orphaned foreign keys break joins and reports."
license: MIT
---

# Referential Integrity Check

## When to use

Orphaned foreign keys break joins and reports.

## Inputs

Schema; FK definitions; load order.

## Steps

1. List relationships incl. unenforced logical FKs
2. Count orphans per relationship and age
3. Trace orphans to load order, deletes, or source gaps
4. Decide quarantine vs reject vs placeholder dimension row
5. Add ongoing checks to pipeline gates

## Output

Orphan report with cause and handling per relationship.

## Quality checks

- Logical FKs included
- causes traced
- gate checks added

## Limits

Inner joins silently dropping orphans understate totals.
