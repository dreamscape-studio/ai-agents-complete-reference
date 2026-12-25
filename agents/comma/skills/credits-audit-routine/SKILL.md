---
name: comma-credits-audit-routine
description: Credit Budgeting: Audit Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Credit Budgeting: Audit Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for audit routine work centred on credit budgeting. Documented basis: credits display as 1,000 = $1 and do not roll over. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Monthly credit allowance on your plan
- Which activities consume credits (hosted models, background tasks, cloud runtime, storage)
- Your personal ceiling below the plan limit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Log credit use per task type for the first two weeks
2. Schedule heavy work early in the cycle, not after credits expire
3. Turn off auto top-ups until one full cycle is understood

## Guardrails specific to this skill
- Design against: Credits expiring unused one month and exhausted mid-task the next.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Top-ups and plan upgrades wait for your yes with the new total shown. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Credit ledger reconciled against the plan statement. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Credits expiring unused one month and exhausted mid-task the next.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
