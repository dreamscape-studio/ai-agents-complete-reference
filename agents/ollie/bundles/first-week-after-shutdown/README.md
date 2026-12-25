# Bundle: First week after shutdown

[Ollie overview](../../README.md) | [Bundles index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Stabilise the household in the seven days after learning a family assistant is closing. Ollie shut down effective 2026-11-06; this bundle is a migration kit, not a way to keep using it.

## Skills in this bundle

- [shutdown-notice-triage](../../skills/shutdown-notice-triage/SKILL.md)
- [family-workflow-inventory](../../skills/family-workflow-inventory/SKILL.md)
- [data-export-request](../../skills/data-export-request/SKILL.md)
- [low-tech-fallbacks](../../skills/low-tech-fallbacks/SKILL.md)

## Prompts to reuse

- [shutdown-notice-triage](../../prompts/shutdown-notice-triage.md)
- [family-workflow-inventory](../../prompts/family-workflow-inventory.md)

## Scripts that do real work here

- [family_workflow_inventory.py](../../scripts/family_workflow_inventory.py) - Rank family workflows by frequency x criticality from CSV
- [migration_planner.py](../../scripts/migration_planner.py) - Dated phased migration plan from a start date

Run any script with `--help` first. All are standard-library Python, read local files only, and make no network calls.

## Sequence

1. Work the skills in the order listed; each produces evidence the next one uses.
2. Use the prompts with a replacement assistant or a general model, pasting only the inputs each prompt names.
3. Run the scripts on your own CSV, JSON, or text files; the built-in examples are illustrative only.

## Bundle outcome

A ranked workflow inventory, an export request log, and paper fallbacks for pickup and deadlines.

## Honesty notes

- Export scope and post-shutdown deletion timing for Ollie are NOT VERIFIED in this reference; record what actually arrives.
- Nothing in this bundle requires, or should be sent to, the closed Ollie service.
