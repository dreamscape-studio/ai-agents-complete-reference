# Persistent Task Board Accessibility: Large-text Path

[Comma overview](../README.md) | [Accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for large-text path work centred on persistent task board. Documented basis: tasks persist with in-progress, needs-review and done states across devices. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- The one-sentence outcome and which state the task should sit in at each stage
- Deadline with timezone and the review surface you will approve from
- Ceiling in money or credits (documented as 1,000 = $1, no rollover)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Barrier and setup
Name the exact barrier (large-text path) and the assistive setup you will test with. Where Comma's support for that setup is not documented in the overview pages, treat it as NOT VERIFIED and test before depending on it.

## Test sequence
1. Create the task with goal, constraints and evidence definition in the brief itself
2. Move it to needs-review before any consequential step, with totals shown
3. Close it only against evidence checked outside Comma

## Fallback path
Keep a second route to the same outcome (another channel, a human, or a manual step) and write down when to switch. An accessible path that fails silently is worse than a slower path that reports.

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
