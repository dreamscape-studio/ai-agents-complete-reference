# Parallel Task Queue Failure Modes: Runaway Repetition

[Comma overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for runaway repetition work centred on parallel task queue. Documented basis: multiple persistent tasks can run while you review others. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Maximum concurrent tasks you can actually review
- Priority rule when tasks compete for credits
- Which tasks may never run unattended
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Runaway Repetition while working on parallel task queue: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Ten tasks finishing at once and none reviewed properly.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Comma resolved confidently in the wrong direction.

## Recovery sequence
1. Cap concurrency at your review capacity, not the plan limit
2. Order the queue by deadline and gate readiness
3. Review needs-review items in one daily pass

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Starting a new consequential task while gates are unreviewed needs your call. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Queue snapshot showing states, ages and credit burn. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Ten tasks finishing at once and none reviewed properly.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
