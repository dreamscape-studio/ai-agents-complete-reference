---
name: comma-gmail-integration-escalation-routine
description: Gmail Integration: Escalation Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Gmail Integration: Escalation Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for escalation routine work centred on gmail integration. Documented basis: connected apps can include email with approval-gated sending. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which mailbox and which labels are in scope
- Draft-only versus send permission
- Senders that must never be auto-handled
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Connect read-only and triage one morning inbox together
2. Enable draft creation; review ten drafts before any send right
3. Test revocation in Google security settings

## Guardrails specific to this skill
- Design against: A draft sent in your name with a tone or fact you never approved.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Sending any email waits for your yes on the exact final text. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Triage record with drafts you approved, edited or rejected. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A draft sent in your name with a tone or fact you never approved.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
