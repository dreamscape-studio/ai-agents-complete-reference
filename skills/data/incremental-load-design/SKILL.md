---
name: incremental-load-design
description: "Use when: Full reloads too slow; incremental extraction needed."
license: MIT
---

# Incremental Load Design

## When to use

Full reloads too slow; incremental extraction needed.

## Inputs

Source change indicators; volumes; late updates.

## Steps

1. Choose watermark: timestamp, sequence, or CDC log
2. Handle late-arriving and updated old records with lookback window
3. Merge/upsert by key; handle deletes explicitly
4. Reconcile incremental vs periodic full compare
5. Store watermark transactionally with load

## Output

Incremental load with late-data and delete handling.

## Quality checks

- Lookback window set
- deletes handled
- reconciliation scheduled

## Limits

Watermark on created-at misses updates to old rows.
