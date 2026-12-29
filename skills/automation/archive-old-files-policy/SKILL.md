---
name: archive-old-files-policy
description: "Use when defining rules to archive stale project files out of active storage."
license: MIT
---

# Archive Old Files Policy

## When to use

Active folders bloat with finished work.

## Inputs

- Project folders
- Age and status criteria
- Archive storage
- Retrieval needs

## Steps

1. Define archive triggers: project closed plus retention period
2. Move with folder structure and a manifest intact
3. Index archives so files remain findable
4. Apply legal holds where retention law requires
5. Test retrieval from archive quarterly

## Output

An archiving policy with index and retrieval tests.

## Quality checks

- Archived projects remain findable
- Legal holds respected
- Retrieval tested quarterly

## Limits

- Deletion after archiving needs explicit retention approval
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
