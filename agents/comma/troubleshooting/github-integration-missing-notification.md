# Troubleshooting GitHub Integration: Missing Notification

[Comma overview](../README.md) | [Troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for missing notification work centred on github integration. Documented basis: repository work can be briefed, reviewed and tracked as tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Symptom
Missing Notification in the context of github integration.

## Likely causes, most common first
- Agent comments or pushes landing on the wrong repository.
- Expired or narrowed permission, changed external page, or a stale standing instruction.
- A retry issued while the first attempt was still running, creating a duplicate.

## Checks in order
1. Connect with the narrowest token that reads issues and diffs
2. Ask for review summaries before any write access
3. Require tests and your read before merge

## Fix and escalate
Fix the narrowest cause first and retest with a read-only request. Escalate to official support with timestamps, the exact instruction and the evidence you collected; do not paste secrets into a support thread.

## Approval gate
Pushing, merging or commenting publicly waits for your explicit yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Review notes tied to commit hashes, not branch names. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Agent comments or pushes landing on the wrong repository.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
