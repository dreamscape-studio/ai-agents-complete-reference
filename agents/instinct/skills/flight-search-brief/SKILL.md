---
name: flight-search-brief
description: "Instinct skill: Flight-search brief. You need flight options compared on total cost and pain, not headline fare."
---

# Instinct skill: Flight-search brief

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You need flight options compared on total cost and pain, not headline fare.

## Inputs to gather first

- Route and date flexibility
- Baggage needs
- Seat or airline constraints
- Latest arrival
- Budget ceiling

## Workflow

1. State baggage and arrival constraints up front so cheap-but-useless fares are filtered
2. Ask for total price including bags and seat fees
3. Require fare rules: refund, change, and basic-economy restrictions
4. Pick from options before any purchase step

## Approval gate

No ticket is bought on a search brief; purchase is a separate approval with passenger names checked letter by letter.

## Evidence of done

Three comparable options with totals, timings, and fare rules, and a recommendation with reasons

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
