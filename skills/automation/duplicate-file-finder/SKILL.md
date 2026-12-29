---
name: duplicate-file-finder
description: "Use when finding and resolving duplicate files by content hash, not name."
license: MIT
---

# Duplicate File Finder

## When to use

Storage wastes space on copies and versions confuse teams.

## Inputs

- Folders to scan
- File types
- Which copy to keep rules
- Backup status

## Steps

1. Hash files to find true duplicates regardless of name
2. Group duplicates with size, date, and location
3. Keep the copy in the canonical location per rules
4. Move extras to a quarantine folder before deletion
5. Report space reclaimed after a waiting period

## Output

Duplicate report with quarantine before deletion.

## Quality checks

- Duplicates proven by hash
- Quarantine period before deletion
- Canonical copies preserved

## Limits

- Similar is not identical
- Never auto-delete near-duplicates
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
