---
name: fambot-calendar-connection-handoff-routine
description: "Google Calendar Connection: Handoff Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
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


## Worked example

**Input.** You message Fambot: "Sort this out: handoff routine work centred on google calendar connection. My hard constraints are Sunday 29 August evening and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For handoff routine work centred on google calendar connection, Fambot works the skill in order: (1) Connect read access first and verify the week view; (2) Keep edit permission off during the accuracy month; (3) Audit visible calendars quarterly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (handoff routine work centred on google calendar connection), plus a plain statement of anything still open. That matches this skill's evidence bar: Visible-calendar inventory with permission states. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **A work calendar full of confidential titles feeding a family digest — the named risk for google calendar connection: handoff routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **Scope creep: a connection granted for one task quietly holds write access to mail, files, or calendar it never needed.** Recovery: Review scopes against the task that justified them; downgrade to read-only or revoke, then re-test the task still works.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in google calendar connection: handoff routine, that means 'handoff routine work centred on google calendar connection' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Evidence for google calendar connection: handoff routine is present and checked at the source: Visible-calendar inventory with permission states.
- [ ] Inputs for google calendar connection: handoff routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in google calendar connection: handoff routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Fambot-specific, applied to google calendar connection: handoff routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.

## Capability grounding

For google calendar connection: handoff routine (handoff routine work centred on google calendar connection), this skill rests on documented Fambot capability: key dates surfaced ready to add to calendar in one click, a tomorrow/week-ahead family calendar view with check-off and assignment, and schedule-change detection with push notification; calendar sync/update only with permission (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
