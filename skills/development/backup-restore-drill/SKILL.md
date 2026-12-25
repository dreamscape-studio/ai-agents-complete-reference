---
name: backup-restore-drill
description: "Use when: Backups exist but restore has never been proven."
license: MIT
---

# Backup Restore Drill

## When to use

Backups exist but restore has never been proven.

## Inputs

Backup system; RPO/RTO targets; data inventory.

## Steps

1. Restore to isolated environment from real backup
2. Time the restore against RTO; check data against RPO
3. Verify application boots and data integrity checks pass
4. Document gaps: missing data, credentials, runbook steps
5. Schedule recurring drills with rotating scenarios

## Output

Restore evidence with timings and gaps.

## Quality checks

- Restore timed
- integrity verified
- gaps owned

## Limits

Untested backups are Schrödinger's data protection.
