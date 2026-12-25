# Carpool Change Coordination Failure Modes: Runaway Repetition

[Fambot overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for runaway repetition work centred on carpool change coordination. Documented basis: pickup and carpool changes need parent-to-parent confirmation. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Carpool families and contact details
- Seat and booster requirements
- Change notification habit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Runaway Repetition while working on carpool change coordination: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- A child waiting because a change lived only in a digest.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Fambot resolved confidently in the wrong direction.

## Recovery sequence
1. Confirm changes directly with the other family
2. Update the shared plan after confirming
3. Keep emergency contacts current

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Pickup changes are confirmed between adults, never assumed. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Carpool roster with confirmed changes. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A child waiting because a change lived only in a digest.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
