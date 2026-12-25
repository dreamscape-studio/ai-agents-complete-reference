# Bundle: Deadlines and conflicts

[Ollie overview](../../README.md) | [Bundles index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Rebuild deadline alerts and conflict warnings without notification fatigue. Ollie shut down effective 2026-11-06; this bundle is a migration kit, not a way to keep using it.

## Skills in this bundle

- [deadline-alert-redesign](../../skills/deadline-alert-redesign/SKILL.md)
- [conflict-warning-redesign](../../skills/conflict-warning-redesign/SKILL.md)
- [escalation-rules](../../skills/escalation-rules/SKILL.md)
- [notification-fatigue-audit](../../skills/notification-fatigue-audit/SKILL.md)

## Prompts to reuse

- [email-alert-mapping](../../prompts/email-alert-mapping.md)
- [reminder-rule-extraction](../../prompts/reminder-rule-extraction.md)

## Scripts that do real work here

- [deadline_alert_planner.py](../../scripts/deadline_alert_planner.py) - Two-stage prepare/last-safe alerts per deadline
- [calendar_conflict_scanner.py](../../scripts/calendar_conflict_scanner.py) - Find overlapping CSV events, same-person first

Run any script with `--help` first. All are standard-library Python, read local files only, and make no network calls.

## Sequence

1. Work the skills in the order listed; each produces evidence the next one uses.
2. Use the prompts with a replacement assistant or a general model, pasting only the inputs each prompt names.
3. Run the scripts on your own CSV, JSON, or text files; the built-in examples are illustrative only.

## Bundle outcome

Two-stage alerts with named owners and an interruption budget.

## Honesty notes

- Export scope and post-shutdown deletion timing for Ollie are NOT VERIFIED in this reference; record what actually arrives.
- Nothing in this bundle requires, or should be sent to, the closed Ollie service.
