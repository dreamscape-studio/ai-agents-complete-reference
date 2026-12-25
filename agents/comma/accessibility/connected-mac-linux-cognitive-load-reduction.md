# Connected Mac and Linux Accessibility: Cognitive Load Reduction

[Comma overview](../README.md) | [Accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for cognitive load reduction work centred on connected mac and linux. Documented basis: a connected Mac/Linux machine can be used, read-only until you allow more. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which machine, and which folders are in scope
- Read-only versus write permission per folder
- Hours when the machine may be woken or used
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Barrier and setup
Name the exact barrier (cognitive load reduction) and the assistive setup you will test with. Where Comma's support for that setup is not documented in the overview pages, treat it as NOT VERIFIED and test before depending on it.

## Test sequence
1. Connect read-only and prove it with a harmless listing task
2. Grant write access to one folder for one task, then review
3. Revoke and confirm the next write attempt fails cleanly

## Fallback path
Keep a second route to the same outcome (another channel, a human, or a manual step) and write down when to switch. An accessible path that fails silently is worse than a slower path that reports.

## Approval gate
Widening from read-only to write is always a fresh, explicit approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Permission record plus a failed-write test after revocation. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Broad home-folder access granted for a narrow task and never narrowed again.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
