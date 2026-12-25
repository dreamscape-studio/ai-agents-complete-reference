---
name: fambot-rsvp-deadline-management
description: RSVP Deadline Management for parents using Fambot's evening text plan and school-email triage. Use when party and school-event RSVPs arrive with reply-by dates and headcount questions.
---

# RSVP Deadline Management

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when party and school-event RSVPs arrive with reply-by dates and headcount questions.

## Steps
1. Note who is invited, whether siblings are included, and the reply-by date
2. Decide yes or no as a family before the digest repeats the reminder
3. Send the RSVP yourself, since Fambot does not send email for you
4. Tell the other parent the answer given so nobody replies twice

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Letting an RSVP sit because the event itself is weeks away. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Sort this out: party and school-event RSVPs arrive with reply-by dates and headcount questions. My hard constraints are Thursday 05 August evening and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For party and school-event RSVPs arrive with reply-by dates and headcount questions, Fambot works the skill in order: (1) Note who is invited, whether siblings are included, and the reply-by date; (2) Decide yes or no as a family before the digest repeats the reminder; (3) Send the RSVP yourself, since Fambot does not send email for you; (4) Tell the other parent the answer given so nobody replies twice. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (party and school-event RSVPs arrive with reply-by dates and headcount questions), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Letting an RSVP sit because the event itself is weeks away — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **The deadline is extracted but the paper copy is lost, unsigned, or still in the school bag, so surfacing did not equal handling.** Recovery: Record where the physical item is, stage the signing moment the evening before, and check off only once it is in the bag.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in rsvp deadline management, that means 'party and school-event RSVPs arrive with reply-by dates and headcount questions' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Evidence for rsvp deadline management is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Note who is invited, whether siblings are included, and the reply-by date.
- [ ] The approval gate held: nothing in rsvp deadline management was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Declining or moving someone else's meeting is communicated, never done silently.
- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.
- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Fambot-specific, applied to rsvp deadline management: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.

## Capability grounding

For rsvp deadline management (party and school-event RSVPs arrive with reply-by dates and headcount questions), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
