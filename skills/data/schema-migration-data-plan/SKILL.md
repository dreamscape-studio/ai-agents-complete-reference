---
name: schema-migration-data-plan
description: "Use when: Data migration between schemas/systems risks loss and downtime."
license: MIT
---

# Schema Migration Data Plan

## When to use

Data migration between schemas/systems risks loss and downtime.

## Inputs

Source/target schemas; volumes; downtime window.

## Steps

1. Map every field incl. type conversions and defaults
2. Decide online vs offline by volume and downtime tolerance
3. Build reconciliation: counts, checksums, sample compares
4. Rehearse on copy; time each phase
5. Cutover checklist with rollback decision point

## Output

Migration plan rehearsed with reconciliation.

## Quality checks

- Field map complete
- rehearsal timed
- reconciliation defined

## Limits

Row counts matching does not prove values migrated correctly.
