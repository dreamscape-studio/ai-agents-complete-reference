# Model Choice per Role Integrations: Scope Review

[Comma overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for scope review work centred on model choice per role. Documented basis: models can be chosen per role, hosted or your own key. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which roles exist (planner, worker, reviewer) in your setup
- Cost ceiling per role
- Quality bar each role must meet
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Assign the cheapest adequate model to routine roles first
2. Compare outputs on the same five tasks before upgrading a role
3. Record cost per task type for two weeks

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Comma.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Comma and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

## Approval gate
Switching a role to a paid own-key model needs your yes with the rate shown. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Cost-per-task log by role with quality notes. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Premium models doing routine work while credits drain unnoticed.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
