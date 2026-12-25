# Team Workspace Pool Security Audits: Prompt-injection Audit

[Comma overview](../README.md) | [Security Audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for prompt-injection audit work centred on team workspace pool. Documented basis: Team Workspace is documented at $80 per seat monthly with a shared credit pool. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Seats, roles and who may approve spending
- Pool rules when one member runs heavy tasks
- Workspace separation between teams or clients
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Audit scope
One surface at a time: team workspace pool. Write down what is in scope, what is excluded, and what evidence you will accept before you start looking.

## Checks in order
1. Write pool rules before inviting the second seat
2. Review per-member usage weekly for the first month
3. Rehearse removing a member and revoking their access

## Findings and remediation
Record each finding as observed fact, risk, fix and retest date. Revoke first and investigate second when access looks wrong; you can always reconnect deliberately.

## Approval gate
Seat changes and pool rule changes need the workspace owner explicit yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Usage report by member plus a removal rehearsal record. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: One member draining the shared pool before a deadline.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
