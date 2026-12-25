# Instinct prompt: Quiet-hours rule

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Batch the non-urgent, define the urgent exception.

## Copy-ready prompt

```text
Record my quiet hours: [window, timezone]. During them, batch non-urgent reports until they end. Only break quiet hours for [urgent definition]. Repeat the rule back so I can check it, and tell me in the weekly summary if it was ever broken and why.
```

## Fill-ins explained

- Window and timezone
- Urgent definition

## What a good reply contains

Rule repeated back accurately, breaches reported weekly.

## If the reply is vague

If everything arrives as urgent, tighten the definition; urgency is a consequence, not a tone.

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
