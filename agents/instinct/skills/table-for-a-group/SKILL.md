---
name: table-for-a-group
description: "Instinct skill: Booking a table for a group. Six or more people, where deposits, set menus, and minimum spends appear."
---

# Instinct skill: Booking a table for a group

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Six or more people, where deposits, set menus, and minimum spends appear.

## Inputs to gather first

- Headcount and how firm it is
- Per-person ceiling
- Deposit tolerance
- Accessibility needs
- Who pays

## Workflow

1. State firm vs expected headcount so the venue is not misled
2. Ask Instinct to surface deposit, set-menu, and minimum-spend terms before booking
3. Confirm the cancellation deadline for reducing numbers
4. Get the group-booking contact name

## Approval gate

Approve any deposit personally; a group deposit is a purchase, and Instinct checks before purchases, so use that pause to re-read the terms.

## Evidence of done

Group reservation with deposit terms, menu constraints, and the date by which numbers can change

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
