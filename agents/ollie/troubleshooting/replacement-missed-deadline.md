# Troubleshooting: The replacement missed a deadline

[Ollie overview](../README.md) | [Troubleshooting index](README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Symptom

The replacement missed a deadline. Context: Ollie shut down effective 2026-11-06, so troubleshooting here concerns migration and replacements, not reviving the closed service.

## Likely cause

Trial trust outran the error log; sender or trigger was unmapped.

## Fix

Log the miss, map the sender and trigger, add an inbox-rule backup for that category, and return the candidate to read-only until it re-earns trust.

## Verify

- Reproduce the original situation once, harmlessly, and confirm the fix holds.
- Update the relevant register, map, or checklist so the next adult inherits the fix.
- If the cause depends on an unconfirmed claim about the closed service, label it NOT VERIFIED and keep the workaround that does not depend on it.
