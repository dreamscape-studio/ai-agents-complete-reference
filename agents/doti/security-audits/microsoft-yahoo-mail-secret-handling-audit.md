# Microsoft and Yahoo Mail Security Audits: Secret-handling Audit

[Doti overview](../README.md) | [Security Audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for secret-handling audit work centred on microsoft and yahoo mail. Documented basis: privacy policy names Microsoft and Yahoo mail depending on availability. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which mailbox and why it is separate from Gmail
- Triage rules per mailbox
- Forwarding rules that might double-process mail
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Audit scope
One surface at a time: microsoft and yahoo mail. Write down what is in scope, what is excluded, and what evidence you will accept before you start looking.

## Checks in order
1. Test availability before relying on it
2. Triage one day and compare with your own scan
3. Decide which mailbox is canonical for urgent mail

## Findings and remediation
Record each finding as observed fact, risk, fix and retest date. Revoke first and investigate second when access looks wrong; you can always reconnect deliberately.

## Approval gate
Sending from any mailbox waits for exact-text approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
One-day triage comparison note. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Urgent mail split across two triaged inboxes and missed in both.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
