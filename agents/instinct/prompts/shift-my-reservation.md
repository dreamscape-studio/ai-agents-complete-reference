# Instinct prompt: Shift my reservation

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Same booking, new time, original protected until the new slot exists.

## Copy-ready prompt

```text
Move my reservation [reference] at [venue] from [current time] to [desired window]. Secure the new time before releasing the old one. Tell me if the menu, deposit, or cancellation terms change, and send the updated reference.
```

## Fill-ins explained

- Reference
- Desired window
- Party-size change if any

## What a good reply contains

Updated reference with any term changes stated plainly.

## If the reply is vague

If the venue must cancel and rebook, ask what happens to your deposit in writing first.

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
