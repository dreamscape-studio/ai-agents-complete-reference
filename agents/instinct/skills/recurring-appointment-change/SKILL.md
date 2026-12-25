---
name: recurring-appointment-change
description: "Instinct skill: Changing a recurring appointment. A weekly or monthly fixture needs a new pattern."
---

# Instinct skill: Changing a recurring appointment

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A weekly or monthly fixture needs a new pattern.

## Inputs to gather first

- Current pattern
- New pattern
- Start date
- Exceptions already booked

## Workflow

1. State whether the change is one occurrence or the whole series
2. List exceptions that must survive
3. Confirm the other party agrees to the new pattern
4. Check the next three occurrences landed correctly

## Approval gate

Series edits are where silent errors breed; verifying three future occurrences catches most of them.

## Evidence of done

Updated series with exceptions intact and the next occurrences verified

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
