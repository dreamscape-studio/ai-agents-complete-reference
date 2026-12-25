# Instinct prompt: Move my dentist appointment

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Windows, not a single slot, and the old appointment protected.

## Copy-ready prompt

```text
Move my dentist appointment on [date/time] to any of these windows: [windows]. It is for [treatment], needs [length]. Secure the new time before releasing the old, tell me any late-change fee before agreeing to it, and confirm the practice's new time in writing.
```

## Fill-ins explained

- Windows
- Treatment and length
- Fee tolerance

## What a good reply contains

New time confirmed by the practice, old slot released, fee if any stated.

## If the reply is vague

If only a shorter slot is offered for a longer treatment, decline and ask again.

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
