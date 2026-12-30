# Fambot — Missed schedule recovery (scheduling-and-reminders)

[Fambot overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Fambot

Fambot is family-logistics AI assistant for parents; email/calendar reader with daily text digest. Beta product. This scheduling-and-reminders guide is written for that shape and ties directly to your calendar permission approval work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current calendar permission approval setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Detect a missed firing within one cycle.
2. Replay with context: what was missed and why it matters.
3. Find the failure point: trigger, queue, device or account.
4. Add a heartbeat so silence itself raises an alert.
5. Apply this with Fambot to your calendar permission approval work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: beta product launched September 2026; pricing, limits and features can change before general availability.

## Evidence of done

- The missed schedule recovery artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Beta product launched September 2026; pricing, limits and features can change before general availability
- Integration scope narrow or unclear: FAQ says Gmail/Google Calendar today, other material names more — NOT VERIFIED which is live for a new user
- Read-only posture: will not send email for you or edit calendar without permission; less autonomous than general agents
- Vendor claims are documented claims, not independent tests.
