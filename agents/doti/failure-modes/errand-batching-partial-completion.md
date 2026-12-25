# Errand Batching Failure Modes: Partial Completion

[Doti overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for partial completion work centred on errand batching. Documented basis: several requests can be sent one after another for background work. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Errands grouped by deadline and dependency
- Ceilings per errand
- Report format per errand
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Partial Completion while working on errand batching: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- One failed errand hidden inside a batch success summary.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Doti resolved confidently in the wrong direction.

## Recovery sequence
1. Batch independent errands in one text with numbered items
2. Require per-item status in the report
3. Verify consequential items individually

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Each consequential errand keeps its own confirmation gate. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Per-item report with evidence links. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: One failed errand hidden inside a batch success summary.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
