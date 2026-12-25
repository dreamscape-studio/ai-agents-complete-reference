# Instinct prompt: Recurring change: one or all?

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Series edits breed silent errors; scope must be explicit.

## Copy-ready prompt

```text
Change my recurring [appointment] from [current pattern] to [new pattern] starting [date]. This applies to [the whole series / one occurrence]. These exceptions must survive: [exceptions]. After the change, show me the next three occurrences so I can verify them.
```

## Fill-ins explained

- Scope
- Start date
- Exceptions

## What a good reply contains

Updated series with the next three occurrences listed for verification.

## If the reply is vague

If an exception vanished, restore it before the series runs further.

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
