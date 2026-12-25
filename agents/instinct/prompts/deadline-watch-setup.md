# Instinct prompt: Deadline watch setup

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Warnings tied to work remaining, not calendar noise.

## Copy-ready prompt

```text
Watch my deadline: [what] due [date/time, timezone]. Warn me at [lead times], and only then or if something changes. The final warning needs my acknowledgement; if I do not respond within [time], escalate by [channel]. Close the watch when I confirm done.
```

## Fill-ins explained

- Deadline with timezone
- Lead times
- Escalation channel

## What a good reply contains

Watch confirmed with warning points and escalation rule restated.

## If the reply is vague

Test the escalation channel once; an untested alarm is decoration.

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
