---
name: comma-calendar-integration-documentation-routine
description: "Calendar Integration: Documentation Routine for Comma, grounded in documented capabilities checked 2026-12-25."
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


## Worked example

**Input.** You message Comma: "Sort this out: documentation routine work centred on calendar integration. My hard constraints are Monday 20 September at 10:45 and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For documentation routine work centred on calendar integration, Comma works the skill in order: (1) Start with conflict detection only, no invites; (2) Prepare invites as drafts for your review; (3) Audit one week of created events against your rules. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (documentation routine work centred on calendar integration), plus a plain statement of anything still open. That matches this skill's evidence bar: Week audit showing events created, moved or declined with reasons. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Double-bookings created confidently across timezones — the named risk for calendar integration: documentation routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in calendar integration: documentation routine, that means 'documentation routine work centred on calendar integration' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Confirm reminders fire at the lead time you actually need, in your timezone.
- [ ] Evidence for calendar integration: documentation routine is present and checked at the source: Week audit showing events created, moved or declined with reasons.
- [ ] Inputs for calendar integration: documentation routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in calendar integration: documentation routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Declining or moving someone else's meeting is communicated, never done silently.
- Comma-specific, applied to calendar integration: documentation routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For calendar integration: documentation routine (documentation routine work centred on calendar integration), this skill rests on documented Comma capability: connected integrations (mail, calendar, Drive, chat channels) used inside persistent tasks with needs-review pauses (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
