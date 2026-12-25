---
name: fambot-music-lesson-schedule-watch
description: Music Lesson Schedule Watch for parents using Fambot's evening text plan and school-email triage. Use when a weekly lesson shifts for recitals, exams, or teacher absence.
---

# Music Lesson Schedule Watch

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when a weekly lesson shifts for recitals, exams, or teacher absence.

## Steps
1. Track lesson time, instrument or book to bring, and practice expectations separately
2. Confirm rescheduled lessons with the teacher yourself
3. Protect practice time in the family plan during busy school weeks
4. Note recital dates as key dates worth adding to the calendar

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Bringing the instrument and forgetting the music book. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: a weekly lesson shifts for recitals, exams, or teacher absence. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (the evening before 20 January)."

**Run.** For a weekly lesson shifts for recitals, exams, or teacher absence, Fambot works the skill in order: (1) Track lesson time, instrument or book to bring, and practice expectations separately; (2) Confirm rescheduled lessons with the teacher yourself; (3) Protect practice time in the family plan during busy school weeks; (4) Note recital dates as key dates worth adding to the calendar. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (a weekly lesson shifts for recitals, exams, or teacher absence), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Bringing the instrument and forgetting the music book — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in music lesson schedule watch, that means 'a weekly lesson shifts for recitals, exams, or teacher absence' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Evidence for music lesson schedule watch is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Track lesson time, instrument or book to bring, and practice expectations separately.
- [ ] The approval gate held: nothing in music lesson schedule watch was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Fambot-specific, applied to music lesson schedule watch: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.

## Capability grounding

For music lesson schedule watch (a weekly lesson shifts for recitals, exams, or teacher absence), this skill rests on documented Fambot capability: key dates surfaced ready to add to calendar in one click, a tomorrow/week-ahead family calendar view with check-off and assignment, and schedule-change detection with push notification; calendar sync/update only with permission (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
