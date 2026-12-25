# Instinct prompt: Allergy-safe booking request

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

The constraint is medical and must reach the booking note verbatim.

## Copy-ready prompt

```text
Book [venue type] for [party] on [date]. One guest has a [allergen] allergy, severity [level]. The venue must confirm it can handle this and record it on the booking note. If a venue cannot confirm, do not book it; tell me instead.
```

## Fill-ins explained

- Allergen and severity exactly
- Cross-contact importance
- Acceptable cuisines

## What a good reply contains

Venue confirmation that the allergy is recorded on the booking, quoted back to you.

## If the reply is vague

If confirmation is second-hand, call the venue yourself before the meal; your health outranks delegation.

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
