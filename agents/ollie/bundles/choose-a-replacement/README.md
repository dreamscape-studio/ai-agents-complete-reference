# Bundle: Choose a replacement

[Ollie overview](../../README.md) | [Bundles index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Evaluate candidates, including no agent at all, on evidence. Ollie shut down effective 2026-11-06; this bundle is a migration kit, not a way to keep using it.

## Skills in this bundle

- [replacement-requirements](../../skills/replacement-requirements/SKILL.md)
- [replacement-shortlisting](../../skills/replacement-shortlisting/SKILL.md)
- [replacement-trial-design](../../skills/replacement-trial-design/SKILL.md)
- [cost-model-comparison](../../skills/cost-model-comparison/SKILL.md)

## Prompts to reuse

- [replacement-requirements](../../prompts/replacement-requirements.md)
- [replacement-shortlisting](../../prompts/replacement-shortlisting.md)

## Scripts that do real work here

- [replacement_scorer.py](../../scripts/replacement_scorer.py) - Weighted scoring of replacement candidates incl. no-agent
- [message_metering_estimator.py](../../scripts/message_metering_estimator.py) - Model the historical metered tiers at a given volume

Run any script with `--help` first. All are standard-library Python, read local files only, and make no network calls.

## Sequence

1. Work the skills in the order listed; each produces evidence the next one uses.
2. Use the prompts with a replacement assistant or a general model, pasting only the inputs each prompt names.
3. Run the scripts on your own CSV, JSON, or text files; the built-in examples are illustrative only.

## Bundle outcome

A shortlist scored against lost workflows, with a read-only trial plan.

## Honesty notes

- Export scope and post-shutdown deletion timing for Ollie are NOT VERIFIED in this reference; record what actually arrives.
- Nothing in this bundle requires, or should be sent to, the closed Ollie service.
