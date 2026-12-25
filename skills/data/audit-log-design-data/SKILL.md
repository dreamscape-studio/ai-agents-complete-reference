---
name: audit-log-design-data
description: "Use when: Who changed what must be answerable for compliance/debugging."
license: MIT
---

# Audit Log Design Data

## When to use

Who changed what must be answerable for compliance/debugging.

## Inputs

Tables in scope; compliance needs; volume.

## Steps

1. Capture actor, action, before/after, timestamp, source
2. Write audit in same transaction as change
3. Make audit append-only with tamper evidence
4. Partition/retain audit separately from operational data
5. Provide query patterns investigators actually need

## Output

Audit trail design with transactional capture.

## Quality checks

- Same-transaction capture
- append-only
- investigator queries ready

## Limits

Audit written after commit loses records on crash.
