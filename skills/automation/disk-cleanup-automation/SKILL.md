---
name: disk-cleanup-automation
description: "Use when automatically clearing caches, temp files, and old downloads safely."
license: MIT
---

# Disk Cleanup Automation

## When to use

Drives fill with junk and work slows or stops.

## Inputs

- Systems affected
- Safe-to-delete categories
- Retention rules
- User notification needs

## Steps

1. Define safe categories: caches, temp files, old installers
2. Exclude user documents and application data by default
3. Report what would be deleted before enabling automation
4. Schedule cleanup and log space reclaimed
5. Alert when free space stays below threshold

## Output

Cleanup rules with dry-run reports and space alerts.

## Quality checks

- Dry run reviewed before automation
- User documents never auto-deleted
- Space reclaimed is logged

## Limits

- Some caches hold offline work
- Verify per application
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
