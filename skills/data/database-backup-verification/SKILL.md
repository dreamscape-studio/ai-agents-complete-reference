---
name: database-backup-verification
description: "Use when: Backups must be proven restorable, complete, and timely."
license: MIT
---

# Database Backup Verification

## When to use

Backups must be proven restorable, complete, and timely.

## Inputs

Backup schedule; retention; restore environment.

## Steps

1. Inventory backups per database with age and size anomalies
2. Restore latest to isolated instance; run integrity checks
3. Verify point-in-time recovery to a chosen timestamp
4. Check backup includes users/roles/extensions as needed
5. Record restore duration against RTO

## Output

Verified restore report with PITR proof.

## Quality checks

- Integrity checked
- PITR demonstrated
- duration vs RTO stated

## Limits

Backup job success message is not restore proof.
