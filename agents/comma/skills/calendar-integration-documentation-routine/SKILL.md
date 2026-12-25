---
name: comma-calendar-integration-documentation-routine
description: Calendar Integration: Documentation Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Calendar Integration: Documentation Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for documentation routine work centred on calendar integration. Documented basis: calendar work can find slots and prepare invites. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which calendars are visible versus writable
- Working hours, buffers and travel time rules
- People who may be invited without asking
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Start with conflict detection only, no invites
2. Prepare invites as drafts for your review
3. Audit one week of created events against your rules

## Guardrails specific to this skill
- Design against: Double-bookings created confidently across timezones.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Sending invites or moving existing events waits for your approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Week audit showing events created, moved or declined with reasons. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Double-bookings created confidently across timezones.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
