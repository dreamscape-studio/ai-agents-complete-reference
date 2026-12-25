# Bundle: Household knowledge base

[Ollie overview](../../README.md) | [Bundles index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Move family memory into notes the household owns and maintains. Ollie shut down effective 2026-11-06; this bundle is a migration kit, not a way to keep using it.

## Skills in this bundle

- [household-memory-audit](../../skills/household-memory-audit/SKILL.md)
- [routine-documentation](../../skills/routine-documentation/SKILL.md)
- [household-knowledge-base](../../skills/household-knowledge-base/SKILL.md)
- [partner-permissions](../../skills/partner-permissions/SKILL.md)

## Prompts to reuse

- [household-memory-audit](../../prompts/household-memory-audit.md)

## Scripts that do real work here

- [household_memory_indexer.py](../../scripts/household_memory_indexer.py) - Index household notes by heading and tag
- [archive_manifest_builder.py](../../scripts/archive_manifest_builder.py) - SHA-256 manifest of a migration archive folder

Run any script with `--help` first. All are standard-library Python, read local files only, and make no network calls.

## Sequence

1. Work the skills in the order listed; each produces evidence the next one uses.
2. Use the prompts with a replacement assistant or a general model, pasting only the inputs each prompt names.
3. Run the scripts on your own CSV, JSON, or text files; the built-in examples are illustrative only.

## Bundle outcome

An indexed, reviewed set of routine and school sheets a stand-in adult can run.

## Honesty notes

- Export scope and post-shutdown deletion timing for Ollie are NOT VERIFIED in this reference; record what actually arrives.
- Nothing in this bundle requires, or should be sent to, the closed Ollie service.
