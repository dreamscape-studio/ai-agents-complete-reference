---
name: reservation-time-shift
description: "Instinct skill: Shifting a reservation time. Same day, different hour: a booking needs a time shift."
---

# Instinct skill: Shifting a reservation time

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Same day, different hour: a booking needs a time shift.

## Inputs to gather first

- Confirmation reference
- Current and desired times
- Party size unchanged or not

## Workflow

1. Ask whether the venue can shift or must rebook
2. Keep the original until the new time is confirmed
3. Re-check any prepayment or set-menu tied to the original slot
4. Get the updated reference

## Approval gate

A shift that changes the menu, deposit, or cancellation terms is a new booking and needs fresh approval.

## Evidence of done

Shifted booking with updated reference and terms unchanged or differences stated

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
