---
name: doti-bookings-purchases-optimisation-routine
description: Bookings and Purchases: Optimisation Routine for Doti, grounded in documented capabilities checked 2026-12-25.
---

# Bookings and Purchases: Optimisation Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for optimisation routine work centred on bookings and purchases. Documented basis: terms describe help with bookings, reservations and purchases. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Spending ceiling per category
- Refundability requirements
- Confirmation evidence you require
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Require options with full totals first
2. Approve the exact item, seller, date and total
3. Save confirmations outside the thread

## Guardrails specific to this skill
- Design against: Duplicate booking from a retry after a slow confirmation.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Paying or booking waits for your yes on the final total screen. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Confirmation number verified with the merchant or venue. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Duplicate booking from a retry after a slow confirmation.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
