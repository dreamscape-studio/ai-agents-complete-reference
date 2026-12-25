---
name: fambot-bring-list-extraction
description: Bring-List Extraction for parents using Fambot's evening text plan and school-email triage. Use when tomorrow needs a list of physical items scattered across two emails.
---

# Bring-List Extraction

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when tomorrow needs a list of physical items scattered across two emails.

## Steps
1. Collect every bring-item into one list grouped by child
2. Mark which items already live in the school bag and which must be added
3. Stage added items by the door during the evening digest review
4. Cross-check against the digest so nothing only you noticed is lost

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Packing from memory while the digest list sits unread on the phone. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: tomorrow needs a list of physical items scattered across two emails. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (the evening before 18 May)."

**Run.** For tomorrow needs a list of physical items scattered across two emails, Fambot works the skill in order: (1) Collect every bring-item into one list grouped by child; (2) Mark which items already live in the school bag and which must be added; (3) Stage added items by the door during the evening digest review; (4) Cross-check against the digest so nothing only you noticed is lost. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (tomorrow needs a list of physical items scattered across two emails), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Packing from memory while the digest list sits unread on the phone — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **An item is extracted from an old newsletter thread and reappears as if new.** Recovery: Date-stamp extracted items with the source email date and expire items whose date has passed.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in bring-list extraction, that means 'tomorrow needs a list of physical items scattered across two emails' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Evidence for bring-list extraction is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Collect every bring-item into one list grouped by child.
- [ ] The approval gate held: nothing in bring-list extraction was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Custody or pickup-authorisation changes are confirmed by the parent directly with the school, not via the plan.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Fambot-specific, applied to bring-list extraction: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.

## Capability grounding

For bring-list extraction (tomorrow needs a list of physical items scattered across two emails), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
