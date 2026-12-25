# OAuth Scope Review Security Audits: Subprocessor Review

[Fambot overview](../README.md) | [Security Audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for subprocessor review work centred on oauth scope review. Documented basis: connection uses OAuth; scopes define real access. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Scopes requested per service
- Read versus write scope differences
- Revocation path in Google account settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Audit scope
One surface at a time: oauth scope review. Write down what is in scope, what is excluded, and what evidence you will accept before you start looking.

## Checks in order
1. Screenshot or record scopes at consent time
2. Revoke in Google settings once as a drill
3. Reconnect with the same narrow scope

## Findings and remediation
Record each finding as observed fact, risk, fix and retest date. Revoke first and investigate second when access looks wrong; you can always reconnect deliberately.

## Approval gate
Approving consent screens is done slowly, scope by scope. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Scope record plus revocation drill result. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Write scopes granted for a read-only job.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
