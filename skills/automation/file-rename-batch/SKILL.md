---
name: file-rename-batch
description: "Use when renaming many files to a consistent, sortable pattern safely."
license: MIT
---

# Batch File Renaming

## When to use

Downloads, photos, or exports have chaotic names.

## Inputs

- File set and location
- Naming pattern wanted
- Date or sequence source
- Backup status

## Steps

1. Back up or copy the set before renaming
2. Define pattern with date, project, and sequence parts
3. Preview the full rename mapping before applying
4. Handle duplicates and illegal characters explicitly
5. Verify counts before and after

## Output

Renamed files with a preview-approved mapping.

## Quality checks

- Preview reviewed before applying
- No files overwritten or lost
- Names sort in intended order

## Limits

- Renaming breaks links in projects that reference old names
- Check first
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
