---
name: fambot-sign-up-slot-deadlines
description: Sign-Up Slot Deadlines for parents using Fambot's evening text plan and school-email triage. Use when volunteer and activity sign-ups close before the event itself is near.
---

# Sign-Up Slot Deadlines

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when volunteer and activity sign-ups close before the event itself is near.

## Steps
1. Record the sign-up closing date separately from the event date
2. Decide early, because popular slots fill before the deadline
3. Confirm your slot in the original sign-up tool; Fambot surfacing it is not registration
4. Put the confirmed slot on the family calendar with preparation time

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Remembering the event and forgetting the earlier sign-up deadline. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: volunteer and activity sign-ups close before the event itself is near. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Sunday 14 March at 12:15)."

**Run.** For volunteer and activity sign-ups close before the event itself is near, Fambot works the skill in order: (1) Record the sign-up closing date separately from the event date; (2) Decide early, because popular slots fill before the deadline; (3) Confirm your slot in the original sign-up tool; Fambot surfacing it is not registration; (4) Put the confirmed slot on the family calendar with preparation time. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (volunteer and activity sign-ups close before the event itself is near), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Remembering the event and forgetting the earlier sign-up deadline — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **An item is extracted from an old newsletter thread and reappears as if new.** Recovery: Date-stamp extracted items with the source email date and expire items whose date has passed.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in sign-up slot deadlines, that means 'volunteer and activity sign-ups close before the event itself is near' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Evidence for sign-up slot deadlines is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Record the sign-up closing date separately from the event date.
- [ ] The approval gate held: nothing in sign-up slot deadlines was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Custody or pickup-authorisation changes are confirmed by the parent directly with the school, not via the plan.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Fambot-specific, applied to sign-up slot deadlines: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.

## Capability grounding

For sign-up slot deadlines (volunteer and activity sign-ups close before the event itself is near), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
