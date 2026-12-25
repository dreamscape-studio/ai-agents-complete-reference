---
name: dining-budget-guardrails
description: "Instinct skill: Dining budget guardrails. You delegate bookings often and want a standing ceiling instead of renegotiating each time."
---

# Instinct skill: Dining budget guardrails

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You delegate bookings often and want a standing ceiling instead of renegotiating each time.

## Inputs to gather first

- Per-person ceiling
- Deposit limit
- Occasions that may exceed it
- Monthly dining cap

## Workflow

1. Set the ceiling as a standing rule and ask Instinct to repeat it back
2. Require options above the ceiling to be labelled, not silently booked
3. Review the month's bookings against the cap in the weekly summary

## Approval gate

The ceiling covers deposits and extras too; an option that breaks it needs your explicit exception.

## Evidence of done

Standing rule on record plus per-booking totals that respect it

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
