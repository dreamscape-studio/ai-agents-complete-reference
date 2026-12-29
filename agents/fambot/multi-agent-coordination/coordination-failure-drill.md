# Fambot — Coordination failure drill (multi-agent-coordination)

[Fambot overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Fambot

Fambot is family-logistics AI assistant for parents; email/calendar reader with daily text digest. Beta product. This multi-agent-coordination guide is written for that shape and ties directly to your carpool change coordination work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current carpool change coordination setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Kill one agent mid-task and watch recovery.
2. Feed one agent stale state and check detection.
3. Verify no double-send or double-pay during recovery.
4. Write the drill results into the runbook.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: beta product launched September 2026; pricing, limits and features can change before general availability.

## Evidence of done

- The coordination failure drill artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Beta product launched September 2026; pricing, limits and features can change before general availability
- Integration scope narrow or unclear: FAQ says Gmail/Google Calendar today, other material names more — NOT VERIFIED which is live for a new user
- Read-only posture: will not send email for you or edit calendar without permission; less autonomous than general agents
- Vendor claims are documented claims, not independent tests.
