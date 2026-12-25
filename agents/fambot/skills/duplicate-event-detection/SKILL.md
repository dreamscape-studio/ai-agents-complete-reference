---
name: fambot-duplicate-event-detection
description: Duplicate Event Detection for parents using Fambot's evening text plan and school-email triage. Use when the same recital appears twice, once from email and once from the calendar.
---

# Duplicate Event Detection

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when the same recital appears twice, once from email and once from the calendar.

## Steps
1. Add surfaced key dates only after checking the calendar for an existing entry
2. Compare start times; a duplicate often differs by timezone or setup time
3. Keep the entry with the fuller details and delete your manual copy yourself
4. Watch for duplicates after every bulk-add session

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Assuming two entries mean two events and double-booking a parent. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Sort this out: the same recital appears twice, once from email and once from the calendar. My hard constraints are Friday 23 April at 16:15 and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For the same recital appears twice, once from email and once from the calendar, Fambot works the skill in order: (1) Add surfaced key dates only after checking the calendar for an existing entry; (2) Compare start times; a duplicate often differs by timezone or setup time; (3) Keep the entry with the fuller details and delete your manual copy yourself; (4) Watch for duplicates after every bulk-add session. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (the same recital appears twice, once from email and once from the calendar), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Assuming two entries mean two events and double-booking a parent — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in duplicate event detection, that means 'the same recital appears twice, once from email and once from the calendar' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Confirm reminders fire at the lead time you actually need, in your timezone.
- [ ] Evidence for duplicate event detection is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Add surfaced key dates only after checking the calendar for an existing entry.
- [ ] The approval gate held: nothing in duplicate event detection was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Declining or moving someone else's meeting is communicated, never done silently.
- Fambot-specific, applied to duplicate event detection: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For duplicate event detection (the same recital appears twice, once from email and once from the calendar), this skill rests on documented Fambot capability: key dates surfaced ready to add to calendar in one click, a tomorrow/week-ahead family calendar view with check-off and assignment, and schedule-change detection with push notification; calendar sync/update only with permission (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
