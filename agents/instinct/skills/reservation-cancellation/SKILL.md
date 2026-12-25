---
name: reservation-cancellation
description: "Instinct skill: Cancelling a reservation cleanly. You cannot go, and a no-show fee or a burned relationship with the venue is at stake."
---

# Instinct skill: Cancelling a reservation cleanly

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You cannot go, and a no-show fee or a burned relationship with the venue is at stake.

## Inputs to gather first

- Confirmation reference
- Cancellation deadline
- Deposit paid and refund terms

## Workflow

1. Ask for cancellation before the deadline, not at it
2. Require written cancellation confirmation
3. Ask explicitly whether any fee was charged or deposit retained
4. Keep the confirmation outside the chat

## Approval gate

Do not accept 'cancelled' without evidence; the evidence is what defeats a later no-show charge.

## Evidence of done

Cancellation confirmation with fee/refund outcome stated in writing

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
