---
name: fambot-conflicting-events-resolution
description: Conflicting Events Resolution for parents using Fambot's evening text plan and school-email triage. Use when two children have events at the same time in different places.
---

# Conflicting Events Resolution

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when two children have events at the same time in different places.

## Steps
1. Name the conflict explicitly in the family plan instead of hoping it resolves
2. Assign one parent per event or arrange a caregiver for one child
3. Decide which event can be shortened, recorded, or missed with least harm
4. Tell both children the plan before the day arrives

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Letting the digest list both events as if listing were solving. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: two children have events at the same time in different places. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (the evening before 26 April)."

**Run.** For two children have events at the same time in different places, Fambot works the skill in order: (1) Name the conflict explicitly in the family plan instead of hoping it resolves; (2) Assign one parent per event or arrange a caregiver for one child; (3) Decide which event can be shortened, recorded, or missed with least harm; (4) Tell both children the plan before the day arrives. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (two children have events at the same time in different places), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Letting the digest list both events as if listing were solving — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A false alarm or duplicate trains both parents to ignore the plan, and a real deadline is then missed.** Recovery: Log false alarms and duplicates with dates, tune the digest, and report repeat extraction errors as beta feedback with the source example.
- **Parallel or queued tasks collide on the same file, account, or recipient and overwrite each other's state.** Recovery: Give each task exclusive scope (paths, accounts, recipients) and a single integration point that merges results in order.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in conflicting events resolution, that means 'two children have events at the same time in different places' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Evidence for conflicting events resolution is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Name the conflict explicitly in the family plan instead of hoping it resolves.
- [ ] The approval gate held: nothing in conflicting events resolution was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.
- Custody or pickup-authorisation changes are confirmed by the parent directly with the school, not via the plan.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Fambot-specific, applied to conflicting events resolution: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.

## Capability grounding

For conflicting events resolution (two children have events at the same time in different places), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
