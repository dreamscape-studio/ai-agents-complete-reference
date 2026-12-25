# Troubleshooting Code Writing Requests: Stale Status

[Folk overview](../README.md) | [Troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for stale status work centred on code writing requests. Documented basis: terms describe writing code and using tools on request. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Symptom
Stale Status in the context of code writing requests.

## Likely causes, most common first
- Plausible code with a subtle security flaw.
- Expired or narrowed permission, changed external page, or a stale standing instruction.
- A retry issued while the first attempt was still running, creating a duplicate.

## Checks in order
1. Brief with acceptance criteria
2. Require diff and test output
3. Review before using the code anywhere real

## Fix and escalate
Fix the narrowest cause first and retest with a read-only request. Escalate to official support with timestamps, the exact instruction and the evidence you collected; do not paste secrets into a support thread.

## Approval gate
Deploying or merging code waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Diff reviewed with test evidence. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Plausible code with a subtle security flaw.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
