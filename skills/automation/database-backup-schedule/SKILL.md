---
name: database-backup-schedule
description: "Use when scheduling database backups with retention and restore verification."
license: MIT
---

# Database Backup Schedule

## When to use

Data loss would harm the business or users.

## Inputs

- Database type and size
- Recovery point needs
- Storage destinations
- Retention policy

## Steps

1. Choose full, incremental, or snapshot strategy by size and change rate
2. Schedule during low-traffic windows
3. Encrypt and copy backups off-site
4. Set retention: daily, weekly, monthly tiers
5. Restore to a test environment on a schedule

## Output

Backup schedule with retention tiers and restore tests.

## Quality checks

- Restore tested in a separate environment
- Off-site encrypted copies exist
- Retention matches recovery needs

## Limits

- Backups containing personal data need lawful retention limits
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
