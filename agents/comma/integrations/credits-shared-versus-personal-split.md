# Credit Budgeting Integrations: Shared-versus-personal Split

[Comma overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for shared-versus-personal split work centred on credit budgeting. Documented basis: credits display as 1,000 = $1 and do not roll over. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Monthly credit allowance on your plan
- Which activities consume credits (hosted models, background tasks, cloud runtime, storage)
- Your personal ceiling below the plan limit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Log credit use per task type for the first two weeks
2. Schedule heavy work early in the cycle, not after credits expire
3. Turn off auto top-ups until one full cycle is understood

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Comma.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Comma and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

## Approval gate
Top-ups and plan upgrades wait for your yes with the new total shown. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Credit ledger reconciled against the plan statement. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Credits expiring unused one month and exhausted mid-task the next.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
