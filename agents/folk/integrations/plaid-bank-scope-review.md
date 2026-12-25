# Plaid Bank Link Integrations: Scope Review

[Folk overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for scope review work centred on plaid bank link. Documented basis: optional Plaid bank linking is read-only and cannot move money per privacy policy. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Accounts linked and why
- Balance and transaction uses (alerts, summaries)
- Unlink rehearsal
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Link only accounts the job needs
2. Test a balance alert against your bank app
3. Rehearse unlinking before depending on alerts

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Folk.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Folk and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

## Approval gate
Bank linking is your decision alone; never share credentials in chat. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert matched to bank app figures. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Financial context shared wider than the job requires.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
