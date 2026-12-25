# Instinct example: Dentist moved without losing the slot

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

> Illustrative worked example written for this reference. It is not a transcript and the replies are not quoted from Instinct.

## Scenario

A check-up must move, and the practice is booked out for weeks.

## Exchange

> You: Move my dentist appointment Tuesday 09:00 to Thursday or Friday morning. Secure the new time before releasing Tuesday. Tell me any late-change fee first.

> Instinct (illustrative reply): Thursday 10:30 available, same length, no fee. Shall I take it and release Tuesday?

> You: Yes.

> Instinct (illustrative reply): Thursday 10:30 confirmed by the practice, Tuesday released. Calendar and reminder updated.

## Why this works

Windows gave the practice something to work with, and secure-first ordering meant the user was never appointmentless.

## Watch out

A single demanded slot usually fails; windows plus secure-first is the pattern.

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.


---

[Back to examples index](../examples/README.md) | [Instinct overview](../README.md)
