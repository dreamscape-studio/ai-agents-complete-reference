---
name: fambot-shared-plan-handoff
description: Shared Plan Handoff for parents using Fambot's evening text plan and school-email triage. Use when one parent travels and the other inherits the whole school week.
---

# Shared Plan Handoff

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when one parent travels and the other inherits the whole school week.

## Steps
1. Walk the week-ahead view together before the trip starts
2. Transfer every assigned item explicitly rather than assuming visibility equals ownership
3. Agree which changes warrant a text to the travelling parent and which do not
4. On return, hand back with a short note on what changed midweek

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
The travelling parent silently editing plans the at-home parent already made. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Set this up as a persistent task: one parent travels and the other inherits the whole school week. One-sentence outcome, deadline the evening before 13 March, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For one parent travels and the other inherits the whole school week, Fambot works the skill in order: (1) Walk the week-ahead view together before the trip starts; (2) Transfer every assigned item explicitly rather than assuming visibility equals ownership; (3) Agree which changes warrant a text to the travelling parent and which do not; (4) On return, hand back with a short note on what changed midweek. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (one parent travels and the other inherits the whole school week), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **The travelling parent silently editing plans the at-home parent already made — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The task record and the chat thread diverge, and two devices show two different truths.** Recovery: Keep intermediate state in the task only; chat carries pointers to it, not the state itself.
- **A false alarm or duplicate trains both parents to ignore the plan, and a real deadline is then missed.** Recovery: Log false alarms and duplicates with dates, tune the digest, and report repeat extraction errors as beta feedback with the source example.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in shared plan handoff, that means 'one parent travels and the other inherits the whole school week' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm cost/credits used by this task type were recorded against the ceiling.
- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Evidence for shared plan handoff is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Walk the week-ahead view together before the trip starts.
- [ ] The approval gate held: nothing in shared plan handoff was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A standing rule created by one task is reviewed before it governs the next ten.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.
- Fambot-specific, applied to shared plan handoff: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.

## Capability grounding

For shared plan handoff (one parent travels and the other inherits the whole school week), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
