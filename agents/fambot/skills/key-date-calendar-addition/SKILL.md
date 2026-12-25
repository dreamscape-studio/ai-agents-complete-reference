---
name: fambot-key-date-calendar-addition
description: Key Date Calendar Addition for parents using Fambot's evening text plan and school-email triage. Use when Fambot surfaces a key date ready to add to the calendar in one click.
---

# Key Date Calendar Addition

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when Fambot surfaces a key date ready to add to the calendar in one click.

## Steps
1. Read the date, time, and child before tapping add
2. Check for an existing duplicate entry from a manual add last month
3. Confirm the added event landed on the shared family calendar, not a personal one
4. Add travel or preparation time yourself if the event needs it

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Bulk-adding every surfaced date without reading any of them. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Sort this out: fambot surfaces a key date ready to add to the calendar in one click. My hard constraints are Sunday 24 January at 11:00 and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For fambot surfaces a key date ready to add to the calendar in one click, Fambot works the skill in order: (1) Read the date, time, and child before tapping add; (2) Check for an existing duplicate entry from a manual add last month; (3) Confirm the added event landed on the shared family calendar, not a personal one; (4) Add travel or preparation time yourself if the event needs it. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (fambot surfaces a key date ready to add to the calendar in one click), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Bulk-adding every surfaced date without reading any of them — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **An invite goes to the wrong person with a similar name, leaking details and missing the real attendee.** Recovery: Confirm full name and address/domain of every attendee before sending; draft invites for review in the first weeks.
- **A false alarm or duplicate trains both parents to ignore the plan, and a real deadline is then missed.** Recovery: Log false alarms and duplicates with dates, tune the digest, and report repeat extraction errors as beta feedback with the source example.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in key date calendar addition, that means 'fambot surfaces a key date ready to add to the calendar in one click' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm reminders fire at the lead time you actually need, in your timezone.
- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Evidence for key date calendar addition is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Read the date, time, and child before tapping add.
- [ ] The approval gate held: nothing in key date calendar addition was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.
- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Fambot-specific, applied to key date calendar addition: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.

## Capability grounding

For key date calendar addition (fambot surfaces a key date ready to add to the calendar in one click), this skill rests on documented Fambot capability: key dates surfaced ready to add to calendar in one click, a tomorrow/week-ahead family calendar view with check-off and assignment, and schedule-change detection with push notification; calendar sync/update only with permission (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
