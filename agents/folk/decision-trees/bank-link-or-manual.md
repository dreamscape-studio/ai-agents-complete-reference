# Bank link or manual money tracking?

[Folk reference](../../README.md) | [decision-trees index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Plaid read-only link versus manual summaries.

## Folk-specific setup

Link only if weekly value beats sensitivity; read-only cannot move money; unlink removes synced copy.

## Decision path

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Never share bank passwords in chat; use official flow only.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.
