# Read-Only Posture Security Audits: Secret-handling Audit

[Fambot overview](../README.md) | [Security Audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for secret-handling audit work centred on read-only posture. Documented basis: Fambot states it does not send email or edit calendars without permission. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Actions you wish it took versus must never take
- Permission prompts you have seen
- Manual steps you accept keeping
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Audit scope
One surface at a time: read-only posture. Write down what is in scope, what is excluded, and what evidence you will accept before you start looking.

## Checks in order
1. List every manual step the digest still requires
2. Grant permissions one at a time, if at all
3. Re-review permissions after any beta change

## Findings and remediation
Record each finding as observed fact, risk, fix and retest date. Revoke first and investigate second when access looks wrong; you can always reconnect deliberately.

## Approval gate
Each new permission is a fresh parent decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Permission register with grant dates and reasons. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Permission creep during beta feature launches.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
