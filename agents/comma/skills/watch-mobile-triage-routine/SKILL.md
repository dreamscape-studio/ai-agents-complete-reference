---
name: comma-watch-mobile-triage-routine
description: Watch and Mobile Review: Triage Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Watch and Mobile Review: Triage Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for triage routine work centred on watch and mobile review. Documented basis: mobile apps and Apple Watch (watchOS 11+ documented) surface tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- What may be approved from the watch versus phone only
- Notification categories worth interrupting you
- Lock-screen privacy settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Limit watch approvals to low-stakes confirmations
2. Tune notifications until only gate decisions interrupt
3. Test a full approval from the phone with totals visible

## Guardrails specific to this skill
- Design against: Approving a payment from a watch face without seeing totals.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Money, sending and booking approvals happen only where full totals are visible. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Notification log showing interruptions versus decisions made. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approving a payment from a watch face without seeing totals.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
