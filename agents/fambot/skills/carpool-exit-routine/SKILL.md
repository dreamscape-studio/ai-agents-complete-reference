---
name: fambot-carpool-exit-routine
description: Carpool Change Coordination: Exit Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# Carpool Change Coordination: Exit Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for exit routine work centred on carpool change coordination. Documented basis: pickup and carpool changes need parent-to-parent confirmation. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Carpool families and contact details
- Seat and booster requirements
- Change notification habit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Confirm changes directly with the other family
2. Update the shared plan after confirming
3. Keep emergency contacts current

## Guardrails specific to this skill
- Design against: A child waiting because a change lived only in a digest.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Pickup changes are confirmed between adults, never assumed. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Carpool roster with confirmed changes. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A child waiting because a change lived only in a digest.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
