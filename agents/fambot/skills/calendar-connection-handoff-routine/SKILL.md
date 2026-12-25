---
name: fambot-calendar-connection-handoff-routine
description: Google Calendar Connection: Handoff Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# Google Calendar Connection: Handoff Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for handoff routine work centred on google calendar connection. Documented basis: calendar connection supports the family view; edits need permission. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Calendars visible to Fambot
- Edit permission posture (off until proven)
- Work calendars that must stay private
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Connect read access first and verify the week view
2. Keep edit permission off during the accuracy month
3. Audit visible calendars quarterly

## Guardrails specific to this skill
- Design against: A work calendar full of confidential titles feeding a family digest.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Enabling calendar edits waits for explicit parent permission. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Visible-calendar inventory with permission states. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A work calendar full of confidential titles feeding a family digest.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
