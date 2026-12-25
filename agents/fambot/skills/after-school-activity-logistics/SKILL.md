---
name: fambot-after-school-activity-logistics
description: After-School Activity Logistics for parents using Fambot's evening text plan and school-email triage. Use when activities stack transport, kit, snacks, and homework into one afternoon.
---

# After-School Activity Logistics

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when activities stack transport, kit, snacks, and homework into one afternoon.

## Steps
1. Map the chain from school exit to home with times for each leg
2. Stage kit and snack before school, not between activities
3. Assign the driving parent and the homework-supervision parent separately
4. Review the chain when a schedule-change push arrives

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Planning each activity alone and discovering the gaps between them. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: activities stack transport, kit, snacks, and homework into one afternoon. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (the evening before 27 July)."

**Run.** For activities stack transport, kit, snacks, and homework into one afternoon, Fambot works the skill in order: (1) Map the chain from school exit to home with times for each leg; (2) Stage kit and snack before school, not between activities; (3) Assign the driving parent and the homework-supervision parent separately; (4) Review the chain when a schedule-change push arrives. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (activities stack transport, kit, snacks, and homework into one afternoon), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Planning each activity alone and discovering the gaps between them — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **An item is extracted from an old newsletter thread and reappears as if new.** Recovery: Date-stamp extracted items with the source email date and expire items whose date has passed.
- **Check-ins become nagging that is muted, and the routine dies quietly.** Recovery: Agree cadence, quiet hours, and a stop word up front; review after a week and cut what does not change behaviour.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in after-school activity logistics, that means 'activities stack transport, kit, snacks, and homework into one afternoon' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Evidence for after-school activity logistics is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Map the chain from school exit to home with times for each leg.
- [ ] The approval gate held: nothing in after-school activity logistics was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Custody or pickup-authorisation changes are confirmed by the parent directly with the school, not via the plan.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Fambot-specific, applied to after-school activity logistics: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- The agent coaches and quizzes; it does not complete exams, assignments, or assessed work in your name.

## Capability grounding

For after-school activity logistics (activities stack transport, kit, snacks, and homework into one afternoon), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
