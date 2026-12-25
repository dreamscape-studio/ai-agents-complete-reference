---
name: appointment-reminder-setup
description: "Instinct skill: Appointment reminder setup. You want reminders that arrive early enough to act on."
---

# Instinct skill: Appointment reminder setup

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You want reminders that arrive early enough to act on.

## Inputs to gather first

- Appointment types
- Lead times
- Travel time
- Channel for reminders

## Workflow

1. Set lead time from travel plus preparation, not a default
2. Choose the channel you actually read
3. Include location and what to bring in the reminder text
4. Test with one appointment before relying on it

## Approval gate

A reminder on a restricted channel is no reminder; WhatsApp availability is geographically restricted, so verify the channel first.

## Evidence of done

Reminders firing on your chosen channel with actionable detail

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
