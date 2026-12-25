# Exit and Export Readiness Migration Guides: Data Cleanup before Move

[Comma overview](../README.md) | [Migration Guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for data cleanup before move work centred on exit and export readiness. Documented basis: self-hosting and export options shape how cleanly you can leave. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Data you must retain: tasks, files, rules, receipts
- Export formats you can open without Comma
- Connected accounts to revoke on exit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Inventory before moving
List everything that must survive the move: open items, standing rules, connected accounts, history you actually reuse. Anything not on the list is allowed to be left behind deliberately.

## Cutover sequence
1. Inventory data and connections in your own register
2. Export or copy one month of work and open it elsewhere
3. Rehearse revocation on a test connection

## Rollback
Keep the old path usable until the new one passes one full real cycle. If cutover fails, revert access first, then diagnose; never debug with both systems acting on the same account.

## Approval gate
Deleting the account waits until exports are verified open. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Opened export files plus revocation checklist with dates. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Discovering at exit that history lives only inside the product.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
