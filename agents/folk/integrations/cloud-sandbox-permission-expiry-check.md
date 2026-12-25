# Private Cloud Sandbox Integrations: Permission Expiry Check

[Folk overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for permission expiry check work centred on private cloud sandbox. Documented basis: a private cloud computer or sandbox exists for some accounts per privacy policy. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Whether your account has a sandbox (NOT VERIFIED until tested)
- Work suitable for background running
- Files that live in the sandbox versus your devices
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Test a small background task and observe completion
2. Inventory files created in the sandbox
3. Download and verify results locally

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Folk.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Folk and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

## Approval gate
Long-running or costly background work needs your ceiling first. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Background task record with verified output. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming sandbox availability on every account.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
