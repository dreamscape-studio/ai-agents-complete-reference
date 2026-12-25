---
name: comma-parallel-queue-exit-routine
description: Parallel Task Queue: Exit Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Parallel Task Queue: Exit Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for exit routine work centred on parallel task queue. Documented basis: multiple persistent tasks can run while you review others. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Maximum concurrent tasks you can actually review
- Priority rule when tasks compete for credits
- Which tasks may never run unattended
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Cap concurrency at your review capacity, not the plan limit
2. Order the queue by deadline and gate readiness
3. Review needs-review items in one daily pass

## Guardrails specific to this skill
- Design against: Ten tasks finishing at once and none reviewed properly.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Starting a new consequential task while gates are unreviewed needs your call. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Queue snapshot showing states, ages and credit burn. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Ten tasks finishing at once and none reviewed properly.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
