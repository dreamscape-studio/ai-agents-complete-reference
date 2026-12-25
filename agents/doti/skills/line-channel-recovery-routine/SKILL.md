---
name: doti-line-channel-recovery-routine
description: LINE Channel: Recovery Routine for Doti, grounded in documented capabilities checked 2026-12-25.
---

# LINE Channel: Recovery Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for recovery routine work centred on line channel. Documented basis: a LINE channel is documented alongside iMessage and RCS. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Why LINE fits your contacts or region
- Message-length and formatting limits
- Which requests belong on which channel
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Send one complete request over LINE and compare handling
2. Keep approvals on one canonical channel
3. Audit a week for channel confusion

## Guardrails specific to this skill
- Design against: Approvals scattered across channels with no single record.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Consequential confirmations happen on your canonical channel only. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Channel comparison note with response quality marks. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approvals scattered across channels with no single record.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
