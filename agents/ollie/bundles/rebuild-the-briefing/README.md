# Bundle: Rebuild the briefing

[Ollie overview](../../README.md) | [Bundles index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Recreate the shared morning briefing in household-owned form. Ollie shut down effective 2026-11-06; this bundle is a migration kit, not a way to keep using it.

## Skills in this bundle

- [briefing-reconstruction](../../skills/briefing-reconstruction/SKILL.md)
- [briefing-cadence-design](../../skills/briefing-cadence-design/SKILL.md)
- [shared-thread-governance](../../skills/shared-thread-governance/SKILL.md)
- [quiet-hours-design](../../skills/quiet-hours-design/SKILL.md)

## Prompts to reuse

- [briefing-reconstruction](../../prompts/briefing-reconstruction.md)

## Scripts that do real work here

- [briefing_reconstructor.py](../../scripts/briefing_reconstructor.py) - Render a shared family briefing from JSON
- [briefing_cadence_simulator.py](../../scripts/briefing_cadence_simulator.py) - Interruptions and reply volume by briefing cadence

Run any script with `--help` first. All are standard-library Python, read local files only, and make no network calls.

## Sequence

1. Work the skills in the order listed; each produces evidence the next one uses.
2. Use the prompts with a replacement assistant or a general model, pasting only the inputs each prompt names.
3. Run the scripts on your own CSV, JSON, or text files; the built-in examples are illustrative only.

## Bundle outcome

A briefing both partners read, at a cadence that survives real mornings.

## Honesty notes

- Export scope and post-shutdown deletion timing for Ollie are NOT VERIFIED in this reference; record what actually arrives.
- Nothing in this bundle requires, or should be sent to, the closed Ollie service.
