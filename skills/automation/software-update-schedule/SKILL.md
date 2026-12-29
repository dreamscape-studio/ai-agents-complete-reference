---
name: software-update-schedule
description: "Use when scheduling operating system and application updates with testing and rollback."
license: MIT
---

# Software Update Schedule

## When to use

Updates are deferred until vulnerabilities or breakage force them.

## Inputs

- Device and server inventory
- Maintenance windows
- Critical applications
- Backup status

## Steps

1. Inventory versions and end-of-life dates
2. Test updates on a pilot group first
3. Schedule deployment in maintenance windows with user notice
4. Back up or snapshot before major updates
5. Report compliance and chase stragglers

## Output

Update schedule with pilot testing and compliance reporting.

## Quality checks

- Pilot group catches breakage first
- Backups verified before major updates
- Compliance visible per device

## Limits

- Never delay critical security patches for convenience
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
