# Gmail Connection Scope Security Audits: Connected-account Audit

[Fambot overview](../README.md) | [Security Audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for connected-account audit work centred on gmail connection scope. Documented basis: the FAQ names Gmail and Google Calendar today; wider scope is NOT VERIFIED. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which mailbox receives school mail
- OAuth scopes requested at connect time
- Mail that must stay out of family processing
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Audit scope
One surface at a time: gmail connection scope. Write down what is in scope, what is excluded, and what evidence you will accept before you start looking.

## Checks in order
1. Review scopes on the consent screen before approving
2. Connect the school-mail inbox, not every mailbox you own
3. Test disconnect and reconnect once

## Findings and remediation
Record each finding as observed fact, risk, fix and retest date. Revoke first and investigate second when access looks wrong; you can always reconnect deliberately.

## Approval gate
Granting OAuth access is a parent decision with scopes read aloud. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Consent-screen scope record with date. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Connecting a work mailbox full of unrelated sensitive mail.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
