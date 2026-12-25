---
name: dietary-constraints-booking
description: "Instinct skill: Booking around dietary constraints. Allergies or dietary rules make the wrong venue a health issue, not a preference."
---

# Instinct skill: Booking around dietary constraints

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Allergies or dietary rules make the wrong venue a health issue, not a preference.

## Inputs to gather first

- Exact allergens and severity
- Cuisines to avoid
- Whether cross-contact matters
- Backup venues

## Workflow

1. Put allergens in the first message, not as an afterthought
2. Ask Instinct to confirm the venue can handle them, not merely that the menu lists a dish
3. Require the constraint to appear on the booking note
4. Carry your own medication regardless of assurances

## Approval gate

Never let the agent soften an allergy into a preference to get a table; if the venue cannot confirm, the answer is a different venue.

## Evidence of done

Reservation whose booking note records the dietary constraint, plus the venue's own confirmation

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
