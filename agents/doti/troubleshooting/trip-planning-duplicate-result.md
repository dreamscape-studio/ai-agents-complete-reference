# Troubleshooting Trip and Weekend Planning: Duplicate Result

[Doti overview](../README.md) | [Troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for duplicate result work centred on trip and weekend planning. Documented basis: trip planning suggests venues and lodging within constraints. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Symptom
Duplicate Result in the context of trip and weekend planning.

## Likely causes, most common first
- A non-refundable booking made from an options request.
- Expired or narrowed permission, changed external page, or a stale standing instruction.
- A retry issued while the first attempt was still running, creating a duplicate.

## Checks in order
1. Ask for options with totals, not bookings
2. Check one lodging cancellation policy in the fine print
3. Book only after totals and terms are shown

## Fix and escalate
Fix the narrowest cause first and retest with a read-only request. Escalate to official support with timestamps, the exact instruction and the evidence you collected; do not paste secrets into a support thread.

## Approval gate
Booking lodging or transport waits for your explicit confirmation. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Options table with totals and cancellation terms. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A non-refundable booking made from an options request.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
