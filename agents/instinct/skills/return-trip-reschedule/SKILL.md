---
name: return-trip-reschedule
description: "Instinct skill: Return-trip reschedule. The trip home needs to move earlier or later."
---

# Instinct skill: Return-trip reschedule

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

The trip home needs to move earlier or later.

## Inputs to gather first

- Booking reference
- New date window
- Reason category (which affects fees)
- Knock-on bookings

## Workflow

1. Check the fare rules before requesting the change
2. Compare change fee plus fare difference against a new ticket
3. Confirm baggage and seat survive the change
4. Update anyone meeting you

## Approval gate

Approve the combined fee-plus-difference figure, not the fee alone.

## Evidence of done

Changed return with new reference and the full cost of the change stated

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
