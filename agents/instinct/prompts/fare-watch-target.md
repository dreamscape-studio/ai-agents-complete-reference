# Instinct prompt: Fare watch at a target price

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Flexible dates, firm price, approval before purchase.

## Copy-ready prompt

```text
Watch fares for [route] between [date range]. Alert me only if the total including [bags] is at or below [target]. Do not buy; I approve first. The watch ends on [date]. Tell me the fare's change and refund rules in the alert.
```

## Fill-ins explained

- Target as a total
- Date range
- Watch expiry

## What a good reply contains

Time-stamped alert at or below target with fare rules, awaiting approval.

## If the reply is vague

Fares move; if the price changed by approval time, re-confirm the total before ticketing.

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
