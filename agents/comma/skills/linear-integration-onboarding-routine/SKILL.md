---
name: comma-linear-integration-onboarding-routine
description: Linear Integration: Onboarding Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Linear Integration: Onboarding Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for onboarding routine work centred on linear integration. Documented basis: issue trackers can feed the task board. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Projects and labels in scope
- Who may be assigned work by the agent
- Status mapping between tracker and task board
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Mirror issues read-only for one sprint
2. Let the agent draft issue updates for review
3. Compare board state against tracker state weekly

## Guardrails specific to this skill
- Design against: Two boards drifting until neither is trusted.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Creating, assigning or closing issues waits for your approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Reconciliation note showing mismatches found and fixed. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Two boards drifting until neither is trusted.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
