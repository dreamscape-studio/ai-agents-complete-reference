---
name: reservation-change
description: "Instinct skill: Changing a reservation. Plans move and an existing booking must shift without being lost."
---

# Instinct skill: Changing a reservation

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Plans move and an existing booking must shift without being lost.

## Inputs to gather first

- Current confirmation reference
- New date/time window
- Party-size change
- Latest acceptable alternative

## Workflow

1. Give the existing reference so the original is amended, not duplicated
2. Ask Instinct to confirm the old slot is released only after the new one is secured
3. Require the updated reference and any fee
4. Check the change in the venue's own message

## Approval gate

If the change triggers a fee or a new deposit, approve the amount before the change is made.

## Evidence of done

Amended booking with new reference and confirmation the old slot was cancelled

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
