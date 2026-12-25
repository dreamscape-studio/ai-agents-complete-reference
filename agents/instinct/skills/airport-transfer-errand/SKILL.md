---
name: airport-transfer-errand
description: "Instinct skill: Airport transfer errand. You want ground transport arranged around a flight. Specific transfer-provider coverage is NOT VERIFIED."
---

# Instinct skill: Airport transfer errand

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You want ground transport arranged around a flight. Specific transfer-provider coverage is NOT VERIFIED.

## Inputs to gather first

- Flight number and arrival time
- Passengers and luggage
- Destination address
- Child-seat or accessibility needs

## Workflow

1. Ask Instinct what it can actually book here before assuming coverage
2. Tie pickup to the flight number so delays shift the pickup
3. Require driver contact method, meeting point, and total price including waiting time
4. Keep a taxi fallback you can execute yourself

## Approval gate

Prepaying an unverified provider is the risk; prefer pay-on-arrival or a cancellable booking until trust is earned.

## Evidence of done

Transfer confirmation with meeting point and delay policy, or an honest statement that this is outside coverage

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
