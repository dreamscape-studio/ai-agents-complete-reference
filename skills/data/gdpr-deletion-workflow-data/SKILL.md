---
name: gdpr-deletion-workflow-data
description: "Use when: Erasure requests must propagate across all data copies."
license: MIT
---

# GDPR Deletion Workflow Data

## When to use

Erasure requests must propagate across all data copies.

## Inputs

Systems inventory; identity keys; legal timelines.

## Steps

1. Map every store holding subject data incl. backups/exports
2. Verify requester identity proportionately
3. Delete/anonymize per store with confirmation log
4. Handle legal-retention exceptions explicitly
5. Confirm completion to requester within deadline

## Output

Erasure workflow with per-store confirmation.

## Quality checks

- All copies mapped
- exceptions explicit
- deadline met

## Limits

Deleting account row while warehouse copies persist violates erasure.
