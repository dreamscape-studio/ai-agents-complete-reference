# Carpool Change Coordination Migration Guides: Account Consolidation

[Fambot overview](../README.md) | [Migration Guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for account consolidation work centred on carpool change coordination. Documented basis: pickup and carpool changes need parent-to-parent confirmation. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Carpool families and contact details
- Seat and booster requirements
- Change notification habit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Inventory before moving
List everything that must survive the move: open items, standing rules, connected accounts, history you actually reuse. Anything not on the list is allowed to be left behind deliberately.

## Cutover sequence
1. Confirm changes directly with the other family
2. Update the shared plan after confirming
3. Keep emergency contacts current

## Rollback
Keep the old path usable until the new one passes one full real cycle. If cutover fails, revert access first, then diagnose; never debug with both systems acting on the same account.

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
