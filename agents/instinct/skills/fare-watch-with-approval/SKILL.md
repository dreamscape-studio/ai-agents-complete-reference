---
name: fare-watch-with-approval
description: "Instinct skill: Fare watch with approval gate. You are flexible and want to buy when a fare drops, without handing over a blank cheque."
---

# Instinct skill: Fare watch with approval gate

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You are flexible and want to buy when a fare drops, without handing over a blank cheque.

## Inputs to gather first

- Route
- Date range
- Target total price
- Baggage included or not
- Watch expiry date

## Workflow

1. Set the target as a total including bags
2. Agree the watch reports a fare and waits, rather than buying
3. Define how long an approval window you can realistically answer in
4. End the watch on a date so it does not run forever

## Approval gate

A fare alert is not a booking; prices can move between alert and approval, so re-confirm the total at purchase.

## Evidence of done

A time-stamped fare alert at or below target, awaiting your approval

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
