---
name: flight-delay-rebooking
description: "Instinct skill: Flight-delay rebooking. Your flight is delayed and the connection or arrival plan is breaking in real time."
---

# Instinct skill: Flight-delay rebooking

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Your flight is delayed and the connection or arrival plan is breaking in real time.

## Inputs to gather first

- Booking reference
- Original itinerary
- Latest acceptable arrival
- Whether overnight stay is acceptable
- Who must be notified

## Workflow

1. Message Instinct as soon as the delay posts, with the reference
2. Ask for rebooking options ranked by arrival time, not departure
3. Check whether the airline must rebook you free before paying for anything new
4. Approve the chosen option and get the new reference
5. Notify the people waiting on you

## Approval gate

Do not pay for a replacement ticket until it is clear the airline will not rebook you; duplicate tickets are rarely refundable.

## Evidence of done

New itinerary with reference, or a clear statement that the airline's own rebooking is the correct route

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
