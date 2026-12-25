---
name: dentist-reschedule
description: "Instinct skill: Rescheduling a dentist appointment. An appointment must move without losing your place in a busy practice."
---

# Instinct skill: Rescheduling a dentist appointment

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

An appointment must move without losing your place in a busy practice.

## Inputs to gather first

- Current appointment
- Acceptable new windows
- Treatment type and length
- Urgency

## Workflow

1. Give windows, not a single slot, so the practice can actually fit you
2. Ask Instinct to secure the new time before releasing the old
3. Confirm the appointment length still matches the treatment
4. Update your calendar and reminder

## Approval gate

If the practice charges for late changes, approve the fee before the move, not after.

## Evidence of done

New appointment confirmed by the practice, old slot released, calendar updated

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
