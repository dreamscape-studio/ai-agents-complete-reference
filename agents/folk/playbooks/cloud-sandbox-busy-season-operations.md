# Private Cloud Sandbox Playbook: Busy-season Operations

[Folk overview](../README.md) | [Playbooks index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for busy-season operations work centred on private cloud sandbox. Documented basis: a private cloud computer or sandbox exists for some accounts per privacy policy. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Whether your account has a sandbox (NOT VERIFIED until tested)
- Work suitable for background running
- Files that live in the sandbox versus your devices
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Phases
1. Prepare: Test a small background task and observe completion
2. Operate: Inventory files created in the sandbox
3. Review: compare evidence against the goal; log cost, errors and near-misses.
4. Adjust or exit: narrow scope, change cadence, or revoke access deliberately.

## Roles and cadence
You own goals, ceilings and gates. Folk owns preparation, watching and drafting. Review weekly while the playbook is new, monthly once three clean cycles are logged.

## Exit criteria
Two consecutive cycles breaking the ceiling, one gate violation, or evidence you cannot verify: any one pauses the playbook for redesign.

## Approval gate
Long-running or costly background work needs your ceiling first. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Background task record with verified output. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming sandbox availability on every account.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
