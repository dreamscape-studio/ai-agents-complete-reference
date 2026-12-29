---
name: backup-verification-checks
description: "Use when automatically verifying backups completed, are intact, and can restore."
license: MIT
---

# Backup Verification Checks

## When to use

Backups fail silently until the day they are needed.

## Inputs

- Backup systems
- Critical data sets
- Verification frequency
- Alert recipients

## Steps

1. Check job success and backup size anomalies daily
2. Verify checksums or integrity on a rotating sample
3. Restore sample files and databases to isolated locations
4. Alert on missed, shrinking, or corrupt backups
5. Report verification status monthly to owners

## Output

Verification reports with restore evidence.

## Quality checks

- Restores proven on samples
- Size anomalies investigated
- Missed backups alert same day

## Limits

- Verification copies of sensitive data need the same protection as originals
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
