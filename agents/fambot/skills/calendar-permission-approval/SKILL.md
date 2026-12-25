---
name: fambot-calendar-permission-approval
description: Calendar Permission Approval for parents using Fambot's evening text plan and school-email triage. Use when Fambot proposes a calendar sync or update that needs your permission.
---

# Calendar Permission Approval

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when Fambot proposes a calendar sync or update that needs your permission.

## Steps
1. Ask to see exactly which events would be added, moved, or deleted before approving
2. Approve the narrow change shown, not blanket calendar editing
3. Verify the result on the shared family calendar afterwards
4. Keep a note of what you approved and when in the connection register

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Approving a sync you have not seen because the digest is usually right. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: fambot proposes a calendar sync or update that needs your permission. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (the evening before 10 August)."

**Run.** For fambot proposes a calendar sync or update that needs your permission, Fambot works the skill in order: (1) Ask to see exactly which events would be added, moved, or deleted before approving; (2) Approve the narrow change shown, not blanket calendar editing; (3) Verify the result on the shared family calendar afterwards; (4) Keep a note of what you approved and when in the connection register. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (fambot proposes a calendar sync or update that needs your permission), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Approving a sync you have not seen because the digest is usually right — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A schedule change is detected but the pickup/carpool owner is not the parent who got the push.** Recovery: Route change alerts to the named owner for that day and require acknowledgement for pickup changes.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in calendar permission approval, that means 'fambot proposes a calendar sync or update that needs your permission' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Evidence for calendar permission approval is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Ask to see exactly which events would be added, moved, or deleted before approving.
- [ ] The approval gate held: nothing in calendar permission approval was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.
- Fambot-specific, applied to calendar permission approval: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.

## Capability grounding

For calendar permission approval (fambot proposes a calendar sync or update that needs your permission), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
