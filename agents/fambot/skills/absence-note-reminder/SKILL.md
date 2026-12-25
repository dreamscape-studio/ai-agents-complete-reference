---
name: fambot-absence-note-reminder
description: Absence Note Reminder for parents using Fambot's evening text plan and school-email triage. Use when a sick child means the school needs a note or call from a parent.
---

# Absence Note Reminder

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when a sick child means the school needs a note or call from a parent.

## Steps
1. Check the school's absence procedure in the original handbook or email
2. Send the note or make the call yourself; Fambot does not send email for you
3. Note expected return date and any work to collect
4. Update the family plan so pickup and activity assignments change too

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Waiting for the digest to handle an absence it cannot report. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Sort this out: a sick child means the school needs a note or call from a parent. My hard constraints are Tuesday 26 October evening and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For a sick child means the school needs a note or call from a parent, Fambot works the skill in order: (1) Check the school's absence procedure in the original handbook or email; (2) Send the note or make the call yourself; Fambot does not send email for you; (3) Note expected return date and any work to collect; (4) Update the family plan so pickup and activity assignments change too. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (a sick child means the school needs a note or call from a parent), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Waiting for the digest to handle an absence it cannot report — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in absence note reminder, that means 'a sick child means the school needs a note or call from a parent' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Confirm reminders fire at the lead time you actually need, in your timezone.
- [ ] Evidence for absence note reminder is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Check the school's absence procedure in the original handbook or email.
- [ ] The approval gate held: nothing in absence note reminder was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.
- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Fambot-specific, applied to absence note reminder: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.

## Capability grounding

For absence note reminder (a sick child means the school needs a note or call from a parent), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
