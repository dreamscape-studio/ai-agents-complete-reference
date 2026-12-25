# Watch and Mobile Review Failure Modes: Silent Failure

[Comma overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for silent failure work centred on watch and mobile review. Documented basis: mobile apps and Apple Watch (watchOS 11+ documented) surface tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- What may be approved from the watch versus phone only
- Notification categories worth interrupting you
- Lock-screen privacy settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Silent Failure while working on watch and mobile review: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Approving a payment from a watch face without seeing totals.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Comma resolved confidently in the wrong direction.

## Recovery sequence
1. Limit watch approvals to low-stakes confirmations
2. Tune notifications until only gate decisions interrupt
3. Test a full approval from the phone with totals visible

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Money, sending and booking approvals happen only where full totals are visible. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Notification log showing interruptions versus decisions made. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approving a payment from a watch face without seeing totals.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
