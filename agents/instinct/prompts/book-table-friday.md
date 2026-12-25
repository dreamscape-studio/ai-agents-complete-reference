# Instinct prompt: Book a table this Friday

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

The classic first delegation: a table for two with a window and a ceiling.

## Copy-ready prompt

```text
Please book a table for [party size] on [date] between [earliest] and [latest] at [venues or cuisine] near [area]. Ceiling [amount] per person including any deposit. Show me the option before confirming, and send the confirmation reference and cancellation terms once booked. If nothing fits, send the two closest options and stop.
```

## Fill-ins explained

- Party size and date window: the facts venues actually need
- Ceiling including deposit: prevents a surprise prepayment
- Closest options fallback: stops silent substitution

## What a good reply contains

Venue, date, time, party size, confirmation reference, deposit if any, and cancellation deadline.

## If the reply is vague

If the reply lacks a reference, ask: 'What is the confirmation reference and the cancellation deadline?' Do not travel on an unreferenced booking.

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
