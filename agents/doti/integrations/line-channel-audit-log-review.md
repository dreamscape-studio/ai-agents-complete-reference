# LINE Channel Integrations: Audit Log Review

[Doti overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for audit log review work centred on line channel. Documented basis: a LINE channel is documented alongside iMessage and RCS. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Why LINE fits your contacts or region
- Message-length and formatting limits
- Which requests belong on which channel
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Send one complete request over LINE and compare handling
2. Keep approvals on one canonical channel
3. Audit a week for channel confusion

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Doti.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Doti and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

## Approval gate
Consequential confirmations happen on your canonical channel only. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Channel comparison note with response quality marks. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approvals scattered across channels with no single record.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
