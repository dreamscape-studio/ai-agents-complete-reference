---
name: folk-subscription-watch-coordination-routine
description: Subscription and Money Watching: Coordination Routine for Folk, grounded in documented capabilities checked 2026-12-25.
---

# Subscription and Money Watching: Coordination Routine

[Folk overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for coordination routine work centred on subscription and money watching. Documented basis: subscription watching was reported; bank link is read-only. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Subscriptions to watch and renewal dates
- Alert lead time
- Cancellation authority (yours)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. List subscriptions from bank transactions together
2. Set alerts before renewal charges
3. Cancel yourself through the merchant

## Guardrails specific to this skill
- Design against: A renewal charged before the alert arrived.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Cancelling or paying subscriptions stays with you. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Renewal alert log matched to charges. Check it against the source system, not against Folk's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A renewal charged before the alert arrived.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
