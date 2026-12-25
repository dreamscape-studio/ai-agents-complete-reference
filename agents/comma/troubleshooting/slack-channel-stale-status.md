# Troubleshooting Slack Channel Operations: Stale Status

[Comma overview](../README.md) | [Troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for stale status work centred on slack channel operations. Documented basis: messaging channels can capture and approve work. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Symptom
Stale Status in the context of slack channel operations.

## Likely causes, most common first
- Approvals given casually in chat being treated as blanket consent.
- Expired or narrowed permission, changed external page, or a stale standing instruction.
- A retry issued while the first attempt was still running, creating a duplicate.

## Checks in order
1. Start in a private channel with only you
2. Require totals and recipients echoed before any approval counts
3. Review a week of channel actions against the task board

## Fix and escalate
Fix the narrowest cause first and retest with a read-only request. Escalate to official support with timestamps, the exact instruction and the evidence you collected; do not paste secrets into a support thread.

## Approval gate
Posting in shared channels in your name waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Channel log reconciled with task states. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approvals given casually in chat being treated as blanket consent.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
