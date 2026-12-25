# Instinct prompt: Meeting move options

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Other people's calendars decide whether a move works.

## Copy-ready prompt

```text
Move my meeting with [attendees] on [date]. It must happen by [deadline] and I cannot do [times]. Propose options to the attendees, do not announce a new time. Show me the message before sending, and confirm who accepted, not just that the invite changed.
```

## Fill-ins explained

- Attendees
- Deadline
- Unavailable times

## What a good reply contains

Proposed options approved by you, then acceptances tracked by name.

## If the reply is vague

An updated invite without acceptances is a hope; chase acceptances explicitly.

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
