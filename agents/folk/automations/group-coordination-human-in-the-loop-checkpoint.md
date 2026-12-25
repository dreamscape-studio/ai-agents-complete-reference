# Group Plan Coordination Automations: Human-in-the-loop Checkpoint

[Folk overview](../README.md) | [Automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for human-in-the-loop checkpoint work centred on group plan coordination. Documented basis: group coordination was reported in 2026; current availability is NOT VERIFIED. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Group members and consent
- What Folk may post in the group
- Private topics banned from group context
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Automation spec
- Trigger: human-in-the-loop checkpoint, stated as an observable event or clock time with timezone.
- Action ceiling: what it may prepare versus what it may execute.
- Quiet rule: message you only on change, exception or deadline risk.
- Stop condition: date, count, budget or your stop word, whichever comes first.

## Build sequence
1. Test availability with a low-stakes plan
2. Treat group threads as public to the group
3. Keep approvals in your private thread

## Runaway guards
Cap repetitions per day, suppress duplicates of the same alert, and require a fresh yes after any error. Review the first week of runs by hand before trusting the cadence.

## Approval gate
Posting in groups in your name waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Group test record with member consent noted. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Private memory resurfacing in a group thread.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
