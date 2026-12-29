---
name: file-backup-automation
description: "Use when scheduling automatic backups of important folders to local or cloud storage."
license: MIT
---

# File Backup Automation

## When to use

Important files exist in only one place.

## Inputs

- Folders to protect
- Storage destinations
- Change frequency
- Retention needs

## Steps

1. Inventory what truly needs backup versus reinstallable files
2. Choose destinations: external drive, cloud, or both
3. Schedule backups and enable version history
4. Encrypt backups containing sensitive data
5. Test restoring sample files monthly

## Output

Scheduled backups with versioning and restore tests.

## Quality checks

- Restore tested, not assumed
- Versions kept for accidental deletions
- Sensitive backups encrypted

## Limits

- A backup that has never been restored is a hope, not a backup
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
