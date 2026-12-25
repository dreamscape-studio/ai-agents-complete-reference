# Granola Meeting Notes Integrations: Revocation Test

[Doti overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for revocation test work centred on granola meeting notes. Documented basis: Granola is named in the privacy policy depending on availability. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Meetings whose notes Doti may read
- Action-item format you want back
- Confidential meetings excluded
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Test whether the connection is live for your account
2. Compare extracted actions against your own notes
3. Have owners confirm actions before they become tasks

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Doti.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Doti and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

## Approval gate
Sending meeting summaries waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Action list with owner confirmations. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Actions assigned to people who never agreed.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
