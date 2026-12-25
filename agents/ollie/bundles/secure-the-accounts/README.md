# Bundle: Secure the accounts

[Ollie overview](../../README.md) | [Bundles index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Revoke grants, check refunds, and track deletion honestly. Ollie shut down effective 2026-11-06; this bundle is a migration kit, not a way to keep using it.

## Skills in this bundle

- [access-revocation](../../skills/access-revocation/SKILL.md)
- [subscription-refund-check](../../skills/subscription-refund-check/SKILL.md)
- [deletion-request-tracking](../../skills/deletion-request-tracking/SKILL.md)
- [privacy-policy-review](../../skills/privacy-policy-review/SKILL.md)

## Prompts to reuse

- [subscription-refund-check](../../prompts/subscription-refund-check.md)

## Scripts that do real work here

- [access_revocation_register.py](../../scripts/access_revocation_register.py) - Report email/calendar grants still open or unverified
- [subscription_refund_estimator.py](../../scripts/subscription_refund_estimator.py) - Estimate prorated refund to match against statements

Run any script with `--help` first. All are standard-library Python, read local files only, and make no network calls.

## Sequence

1. Work the skills in the order listed; each produces evidence the next one uses.
2. Use the prompts with a replacement assistant or a general model, pasting only the inputs each prompt names.
3. Run the scripts on your own CSV, JSON, or text files; the built-in examples are illustrative only.

## Bundle outcome

A revocation register with verification dates and a refund matched to a statement.

## Honesty notes

- Export scope and post-shutdown deletion timing for Ollie are NOT VERIFIED in this reference; record what actually arrives.
- Nothing in this bundle requires, or should be sent to, the closed Ollie service.
