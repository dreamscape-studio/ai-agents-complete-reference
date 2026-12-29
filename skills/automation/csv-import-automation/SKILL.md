---
name: csv-import-automation
description: "Use when importing recurring CSV files into a database or spreadsheet reliably."
license: MIT
---

# CSV Import Automation

## When to use

The same CSV import repeats weekly with manual cleanup.

## Inputs

- CSV sources and formats
- Target system
- Column mappings
- Validation rules

## Steps

1. Profile the CSV: encoding, delimiters, date formats
2. Map columns explicitly and validate types per row
3. Reject bad rows to an error file with reasons
4. Make imports idempotent so reruns do not duplicate
5. Report rows imported, skipped, and rejected

## Output

An import pipeline with validation and error reporting.

## Quality checks

- Rerunning an import creates no duplicates
- Bad rows reported with reasons
- Counts reconcile with the source file

## Limits

- Never import untrusted files without validation and size limits
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
