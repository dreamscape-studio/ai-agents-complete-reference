---
name: fambot-google-calendar-connection-setup
description: Google Calendar Connection Setup for parents using Fambot's evening text plan and school-email triage. Use when the family calendar connection powers tomorrow and week-ahead views.
---

# Google Calendar Connection Setup

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when the family calendar connection powers tomorrow and week-ahead views.

## Steps
1. Confirm which Google Calendar holds school and activity events before connecting
2. Check that both parents can see that calendar outside Fambot first
3. Verify one known event appears correctly in the tomorrow view
4. Remember calendar edits need your permission; review what you approve

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Connecting a personal calendar while family events live on another one. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Sort this out: the family calendar connection powers tomorrow and week-ahead views. My hard constraints are the evening before 20 August and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For the family calendar connection powers tomorrow and week-ahead views, Fambot works the skill in order: (1) Confirm which Google Calendar holds school and activity events before connecting; (2) Check that both parents can see that calendar outside Fambot first; (3) Verify one known event appears correctly in the tomorrow view; (4) Remember calendar edits need your permission; review what you approve. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (the family calendar connection powers tomorrow and week-ahead views), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Connecting a personal calendar while family events live on another one — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **Scope creep: a connection granted for one task quietly holds write access to mail, files, or calendar it never needed.** Recovery: Review scopes against the task that justified them; downgrade to read-only or revoke, then re-test the task still works.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in google calendar connection setup, that means 'the family calendar connection powers tomorrow and week-ahead views' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Evidence for google calendar connection setup is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Confirm which Google Calendar holds school and activity events before connecting.
- [ ] The approval gate held: nothing in google calendar connection setup was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Declining or moving someone else's meeting is communicated, never done silently.
- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.
- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Fambot-specific, applied to google calendar connection setup: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.

## Capability grounding

For google calendar connection setup (the family calendar connection powers tomorrow and week-ahead views), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
