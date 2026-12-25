# Case study: flight price watch (illustrative)

[Folk reference](../../README.md) | [case-studies index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Illustrative: fare watcher with threshold, expiry, and separate booking approval.

## Folk-specific setup

Fictional traveller alerts once below threshold, verifies on airline site, then books manually.

## Narrative and lessons

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Illustrative only; fares change constantly.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.
