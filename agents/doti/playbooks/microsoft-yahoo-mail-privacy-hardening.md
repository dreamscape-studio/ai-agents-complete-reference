# Microsoft and Yahoo Mail Playbook: Privacy Hardening

[Doti overview](../README.md) | [Playbooks index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for privacy hardening work centred on microsoft and yahoo mail. Documented basis: privacy policy names Microsoft and Yahoo mail depending on availability. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which mailbox and why it is separate from Gmail
- Triage rules per mailbox
- Forwarding rules that might double-process mail
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Phases
1. Prepare: Test availability before relying on it
2. Operate: Triage one day and compare with your own scan
3. Review: compare evidence against the goal; log cost, errors and near-misses.
4. Adjust or exit: narrow scope, change cadence, or revoke access deliberately.

## Roles and cadence
You own goals, ceilings and gates. Doti owns preparation, watching and drafting. Review weekly while the playbook is new, monthly once three clean cycles are logged.

## Exit criteria
Two consecutive cycles breaking the ceiling, one gate violation, or evidence you cannot verify: any one pauses the playbook for redesign.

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
