---
name: data-sync-workflow
description: "Use when synchronising data between two systems without duplicates or silent overwrites."
license: MIT
---

# Data Sync Workflow

## When to use

The same records live in two tools and drift apart.

## Inputs

- Source and target systems
- Record identifiers
- Conflict rules
- Sync frequency

## Steps

1. Decide which system owns each field
2. Match records by stable IDs, never by name alone
3. Define conflict resolution before the first sync
4. Log every create, update, and skip with reasons
5. Run a small pilot set and verify before full sync

## Output

A sync workflow with ownership rules and audit log.

## Quality checks

- No duplicates created in pilot
- Conflicts follow written rules
- Every change is logged

## Limits

- Two-way sync without ownership rules corrupts data
- Decide ownership first
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
