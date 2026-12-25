# Instinct prompt: Trip outline before bookings

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

A trip with interacting parts; outline approval precedes any purchase.

## Copy-ready prompt

```text
Plan a trip to [destination] from [dates], [travellers], total budget [amount]. First send an outline: route, where we sleep each night, rough cost per part, and the trade-offs. Do not book anything until I approve the outline, and after that I approve each paid part separately.
```

## Fill-ins explained

- Dates and flexibility
- Total budget
- Must-do and must-avoid list

## What a good reply contains

Outline with per-part estimates and explicit trade-offs, nothing booked.

## If the reply is vague

If the outline quietly assumes bookings, restate: outline first, purchases later, one approval each.

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
