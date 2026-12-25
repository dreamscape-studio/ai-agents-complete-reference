# Persistent Task Board Failure Modes: Lockout or Lost Access

[Comma overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for lockout or lost access work centred on persistent task board. Documented basis: tasks persist with in-progress, needs-review and done states across devices. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- The one-sentence outcome and which state the task should sit in at each stage
- Deadline with timezone and the review surface you will approve from
- Ceiling in money or credits (documented as 1,000 = $1, no rollover)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Lockout or Lost Access while working on persistent task board: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- A task closed on the agent summary while the external action never landed.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Comma resolved confidently in the wrong direction.

## Recovery sequence
1. Create the task with goal, constraints and evidence definition in the brief itself
2. Move it to needs-review before any consequential step, with totals shown
3. Close it only against evidence checked outside Comma

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
The needs-review pause is the gate: nothing consequential leaves that state without your explicit yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
The closed task showing its evidence link, confirmation or diff, checked at the source. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A task closed on the agent summary while the external action never landed.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
