# Caddy — Missed schedule recovery (scheduling-and-reminders)

[Caddy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Caddy

Caddy is hosted messaging assistant; optional iOS/Android management apps. This scheduling-and-reminders guide is written for that shape and ties directly to your check in and travel day nudges work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current check in and travel day nudges setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Detect a missed firing within one cycle.
2. Replay with context: what was missed and why it matters.
3. Find the failure point: trigger, queue, device or account.
4. Add a heartbeat so silence itself raises an alert.
5. Apply this with Caddy to your check in and travel day nudges work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: unconfirmed claims are marked NOT VERIFIED.

## Evidence of done

- The missed schedule recovery artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- unconfirmed claims are marked NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
