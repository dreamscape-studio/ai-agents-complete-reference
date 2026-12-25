---
name: cdc-setup-review
description: "Use when: Change data capture must stream changes without loss or duplicates."
license: MIT
---

# CDC Setup Review

## When to use

Change data capture must stream changes without loss or duplicates.

## Inputs

Source DB; CDC tool; consumer needs; ordering.

## Steps

1. Verify log retention covers consumer downtime window
2. Define initial snapshot plus streaming handoff without gap
3. Handle schema changes in stream explicitly
4. Dedupe/order by log position in consumer
5. Monitor lag and slot/retention growth

## Output

CDC pipeline with snapshot handoff and lag alerts.

## Quality checks

- No-gap handoff proven
- schema changes handled
- lag alerted

## Limits

CDC slot left unconsumed fills source disk.
