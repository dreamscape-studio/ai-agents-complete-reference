# Doti — Retry policy (reliability-engineering)

[Doti overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Doti

Doti is hosted, messaging-first personal AI agent; individual consumers, 18+. This reliability-engineering guide is written for that shape and ties directly to your bookings purchases optimisation routine work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current bookings purchases optimisation routine setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Decide what must never fail silently and what may wait until morning.
2. Make retries idempotent so a repeat never double-sends or double-pays.
3. Test backup restore, not just backup creation.
4. Write the incident runbook before the incident, with named owners.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: 18 or older; individual consumers only..

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- 18 or older; individual consumers only.
- Website capability depends on the site; logins, captchas, and site rules can
- Inbox/calendar features need a connected Google account.
- Vendor claims are documented claims, not independent tests.
