---
name: fambot-field-trips-maintenance-routine
description: Field Trip Preparation: Maintenance Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# Field Trip Preparation: Maintenance Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for maintenance routine work centred on field trip preparation. Documented basis: field trips combine slips, money, kit and timing. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Trip requirements per school
- Payment method and ceiling
- Kit list and departure time
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Work backwards from departure: slip, money, kit, wake time
2. Photograph packed kit the night before
3. Confirm return time and pickup point

## Guardrails specific to this skill
- Design against: Money or slip forgotten while kit was perfect.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Payments and signatures stay with parents. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Trip pack checklist completed the evening before. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Money or slip forgotten while kit was perfect.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
