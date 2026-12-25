# Watch and Mobile Review Evaluations: Regression after Update

[Comma overview](../README.md) | [Evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for regression after update work centred on watch and mobile review. Documented basis: mobile apps and Apple Watch (watchOS 11+ documented) surface tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- What may be approved from the watch versus phone only
- Notification categories worth interrupting you
- Lock-screen privacy settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Protocol
1. Limit watch approvals to low-stakes confirmations
2. Tune notifications until only gate decisions interrupt
3. Test a full approval from the phone with totals visible

## Test set
Build ten cases before you start: six ordinary, two edge cases, one ambiguous, one that should be refused or escalated. Write the expected outcome for each in advance so scoring is not vibes.

## Scoring and pass bar
Score correctness, evidence quality, cost and whether the gate held. Decide the pass bar now (for example: 9/10 correct, zero gate violations) and record failures verbatim for the next run.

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
