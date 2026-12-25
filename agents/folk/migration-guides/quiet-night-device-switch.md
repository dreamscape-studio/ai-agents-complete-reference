# Night Quiet Behaviour Migration Guides: Device Switch

[Folk overview](../README.md) | [Migration Guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for device switch work centred on night quiet behaviour. Documented basis: Folk does not text at night per FAQ; one official page nuance is NOT VERIFIED here. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Your night window and timezone
- Exceptions you allow
- Travel timezone handling
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Inventory before moving
List everything that must survive the move: open items, standing rules, connected accounts, history you actually reuse. Anything not on the list is allowed to be left behind deliberately.

## Cutover sequence
1. State quiet hours explicitly in standing rules
2. Test one scheduled item across the boundary
3. Log any night messages with timestamps

## Rollback
Keep the old path usable until the new one passes one full real cycle. If cutover fails, revert access first, then diagnose; never debug with both systems acting on the same account.

## Approval gate
Night exceptions are set by you, never inferred. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Night-message log, ideally empty. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A routine waking you at 3 a.m. in a new timezone.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
