# LINE Channel Playbook: Cost Discipline

[Doti overview](../README.md) | [Playbooks index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for cost discipline work centred on line channel. Documented basis: a LINE channel is documented alongside iMessage and RCS. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Why LINE fits your contacts or region
- Message-length and formatting limits
- Which requests belong on which channel
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Phases
1. Prepare: Send one complete request over LINE and compare handling
2. Operate: Keep approvals on one canonical channel
3. Review: compare evidence against the goal; log cost, errors and near-misses.
4. Adjust or exit: narrow scope, change cadence, or revoke access deliberately.

## Roles and cadence
You own goals, ceilings and gates. Doti owns preparation, watching and drafting. Review weekly while the playbook is new, monthly once three clean cycles are logged.

## Exit criteria
Two consecutive cycles breaking the ceiling, one gate violation, or evidence you cannot verify: any one pauses the playbook for redesign.

## Approval gate
Consequential confirmations happen on your canonical channel only. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Channel comparison note with response quality marks. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approvals scattered across channels with no single record.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
