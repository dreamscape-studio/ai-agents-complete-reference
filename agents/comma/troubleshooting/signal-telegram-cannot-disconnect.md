# Troubleshooting Signal and Telegram Channels: Cannot Disconnect

[Comma overview](../README.md) | [Troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for cannot disconnect work centred on signal and telegram channels. Documented basis: Signal and Telegram are documented capture and approval surfaces. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Symptom
Cannot Disconnect in the context of signal and telegram channels.

## Likely causes, most common first
- Third-party messages treated as your instructions.
- Expired or narrowed permission, changed external page, or a stale standing instruction.
- A retry issued while the first attempt was still running, creating a duplicate.

## Checks in order
1. Capture tasks from one chat for a week
2. Require the task link or ID in every approval
3. Test that a forwarded message cannot trigger action

## Fix and escalate
Fix the narrowest cause first and retest with a read-only request. Escalate to official support with timestamps, the exact instruction and the evidence you collected; do not paste secrets into a support thread.

## Approval gate
Actions triggered from messaging still pause at needs-review for consequential steps. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Capture log with task IDs created from messages. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Third-party messages treated as your instructions.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
