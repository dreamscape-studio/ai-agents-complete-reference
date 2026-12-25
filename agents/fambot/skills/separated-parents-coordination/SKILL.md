---
name: fambot-separated-parents-coordination
description: Separated Parents Coordination for parents using Fambot's evening text plan and school-email triage. Use when two households share school logistics without sharing everything else.
---

# Separated Parents Coordination

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when two households share school logistics without sharing everything else.

## Steps
1. Agree which school information both households receive and through which inbox
2. Use the shared plan for child logistics only, keeping other matters separate
3. Confirm who signs slips and pays fees for each activity in writing
4. Keep the child's schedule identical in both homes' calendars

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Letting a shared account blur boundaries either parent needs. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: two households share school logistics without sharing everything else. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Thursday 09 September, before 20:00)."

**Run.** For two households share school logistics without sharing everything else, Fambot works the skill in order: (1) Agree which school information both households receive and through which inbox; (2) Use the shared plan for child logistics only, keeping other matters separate; (3) Confirm who signs slips and pays fees for each activity in writing; (4) Keep the child's schedule identical in both homes' calendars. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (two households share school logistics without sharing everything else), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Letting a shared account blur boundaries either parent needs — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A schedule change is detected but the pickup/carpool owner is not the parent who got the push.** Recovery: Route change alerts to the named owner for that day and require acknowledgement for pickup changes.
- **A shared/published item exposes more than intended because its visibility setting was never checked.** Recovery: Check private-versus-published before sharing any link, and re-check after edits; public listings may go through safety checks but visibility is your control.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in separated parents coordination, that means 'two households share school logistics without sharing everything else' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Evidence for separated parents coordination is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Agree which school information both households receive and through which inbox.
- [ ] The approval gate held: nothing in separated parents coordination was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.
- Fambot-specific, applied to separated parents coordination: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Passwords, codes, IDs, and other people's private details do not belong in memory, stories, or shared items.

## Capability grounding

For separated parents coordination (two households share school logistics without sharing everything else), this skill rests on documented Fambot capability: multiple kids, schools and schedules under a shared family account so both parents get the same plan (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
