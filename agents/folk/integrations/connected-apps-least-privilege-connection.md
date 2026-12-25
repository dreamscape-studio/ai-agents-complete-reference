# Connected Apps Integrations: Least-privilege Connection

[Folk overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for least-privilege connection work centred on connected apps. Documented basis: Gmail, Calendar, Drive and Notion can be connected and disconnected. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Apps in scope and read versus write posture
- Data each app exposes
- Disconnect rehearsal
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Connect read-only where offered, one app at a time
2. Prove value with one real task per app
3. Rehearse disconnecting each app

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Folk.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Folk and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

## Approval gate
Widening any app scope needs your explicit yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Connection register with scopes and dates. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Every app connected on day one with no evaluation.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
