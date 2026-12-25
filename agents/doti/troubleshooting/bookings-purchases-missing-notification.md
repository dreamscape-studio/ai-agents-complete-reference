# Troubleshooting Bookings and Purchases: Missing Notification

[Doti overview](../README.md) | [Troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for missing notification work centred on bookings and purchases. Documented basis: terms describe help with bookings, reservations and purchases. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Symptom
Missing Notification in the context of bookings and purchases.

## Likely causes, most common first
- Duplicate booking from a retry after a slow confirmation.
- Expired or narrowed permission, changed external page, or a stale standing instruction.
- A retry issued while the first attempt was still running, creating a duplicate.

## Checks in order
1. Require options with full totals first
2. Approve the exact item, seller, date and total
3. Save confirmations outside the thread

## Fix and escalate
Fix the narrowest cause first and retest with a read-only request. Escalate to official support with timestamps, the exact instruction and the evidence you collected; do not paste secrets into a support thread.

## Approval gate
Paying or booking waits for your yes on the final total screen. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Confirmation number verified with the merchant or venue. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Duplicate booking from a retry after a slow confirmation.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
