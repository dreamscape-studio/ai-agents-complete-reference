---
name: missed-connection-triage
description: "Instinct skill: Missed-connection triage. A late inbound flight makes the onward leg impossible."
---

# Instinct skill: Missed-connection triage

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A late inbound flight makes the onward leg impossible.

## Inputs to gather first

- Both flight numbers
- Connection airport
- Checked baggage status
- Final destination deadline

## Workflow

1. Establish whether both legs are on one ticket, which decides who owes you a rebooking
2. Ask for the next routings including other airports serving the destination
3. Confirm baggage handling on the new routing
4. Keep receipts for food or hotel if the airline owes them

## Approval gate

Separate tickets mean separate contracts; approve any new purchase knowing the missed leg may not be refunded.

## Evidence of done

Rebooked routing with baggage plan and a receipt list for any claim

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
