# Medication reminder — troubleshooting

[Folk reference](../../README.md) | [troubleshooting index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Symptom-first fixes when this Folk workflow misbehaves. Simple dose-time reminders with taken/missed logging.

## Folk-specific setup

Check channel notifications, quiet hours, pause state, connected-app permissions, and memory entries before re-creating anything. Original setup: Enter schedule exactly as prescribed, reminder times, and escalation if missed; keep details minimal.

## Fix sequence

Symptoms and first checks:
- No messages: channel notifications, quiet hours, pause state, expiry passed.
- Too many messages: cadence too high, threshold too loose, duplicate routines.
- Wrong facts: stale memory entry, wrong connected account, timezone drift after travel.
- Action without approval: restate draft-only rule, review permissions, disconnect write access if needed.
Escalate via official support with time, channel, and what you asked; include screenshots only after redacting secrets.

## Guardrails

Reminders only, never dosage advice; confirm changes with prescriber/pharmacist.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.
