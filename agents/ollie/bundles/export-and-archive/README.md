# Bundle: Export and archive

[Ollie overview](../../README.md) | [Bundles index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Get what data can be got, prove what is missing, and file it safely. Ollie shut down effective 2026-11-06; this bundle is a migration kit, not a way to keep using it.

## Skills in this bundle

- [data-export-request](../../skills/data-export-request/SKILL.md)
- [export-completeness-audit](../../skills/export-completeness-audit/SKILL.md)
- [export-file-organization](../../skills/export-file-organization/SKILL.md)
- [export-redaction](../../skills/export-redaction/SKILL.md)
- [archive-retention](../../skills/archive-retention/SKILL.md)

## Prompts to reuse

- [data-export-request](../../prompts/data-export-request.md)
- [export-completeness-audit](../../prompts/export-completeness-audit.md)

## Scripts that do real work here

- [export_completeness_check.py](../../scripts/export_completeness_check.py) - Check an export for expected workflow categories
- [export_redactor.py](../../scripts/export_redactor.py) - Redact emails, phones, URLs and named words from exports
- [archive_manifest_builder.py](../../scripts/archive_manifest_builder.py) - SHA-256 manifest of a migration archive folder

Run any script with `--help` first. All are standard-library Python, read local files only, and make no network calls.

## Sequence

1. Work the skills in the order listed; each produces evidence the next one uses.
2. Use the prompts with a replacement assistant or a general model, pasting only the inputs each prompt names.
3. Run the scripts on your own CSV, JSON, or text files; the built-in examples are illustrative only.

## Bundle outcome

An export with a manifest, a gap list, and a redacted copy for sharing questions.

## Honesty notes

- Export scope and post-shutdown deletion timing for Ollie are NOT VERIFIED in this reference; record what actually arrives.
- Nothing in this bundle requires, or should be sent to, the closed Ollie service.
