# Bundle: Meals and groceries

[Ollie overview](../../README.md) | [Bundles index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Preserve meal rotations and one canonical grocery list. Ollie shut down effective 2026-11-06; this bundle is a migration kit, not a way to keep using it.

## Skills in this bundle

- [meal-plan-preservation](../../skills/meal-plan-preservation/SKILL.md)
- [grocery-list-migration](../../skills/grocery-list-migration/SKILL.md)

## Prompts to reuse

- [meal-plan-preservation](../../prompts/meal-plan-preservation.md)
- [grocery-list-migration](../../prompts/grocery-list-migration.md)

## Scripts that do real work here

- [meal_plan_rotator.py](../../scripts/meal_plan_rotator.py) - Rotate meals across days without immediate repeats
- [grocery_list_merger.py](../../scripts/grocery_list_merger.py) - Merge and deduplicate grocery lists with quantities

Run any script with `--help` first. All are standard-library Python, read local files only, and make no network calls.

## Sequence

1. Work the skills in the order listed; each produces evidence the next one uses.
2. Use the prompts with a replacement assistant or a general model, pasting only the inputs each prompt names.
3. Run the scripts on your own CSV, JSON, or text files; the built-in examples are illustrative only.

## Bundle outcome

A rotation the cook trusts and a list the whole household feeds.

## Honesty notes

- Export scope and post-shutdown deletion timing for Ollie are NOT VERIFIED in this reference; record what actually arrives.
- Nothing in this bundle requires, or should be sent to, the closed Ollie service.
