---
name: fambot-library-book-due-dates
description: Library Book Due Dates for parents using Fambot's evening text plan and school-email triage. Use when library books must return on a specific weekday or fines and holds follow.
---

# Library Book Due Dates

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when library books must return on a specific weekday or fines and holds follow.

## Steps
1. Note which child has which book and its due day
2. Put returning books into the bring-list the evening before
3. Keep library books in one home location so they can be found
4. Check whether renewal is possible through the library itself

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Searching the house at breakfast for a book due that morning. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: library books must return on a specific weekday or fines and holds follow. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Sunday 10 January, before 18:00)."

**Run.** For library books must return on a specific weekday or fines and holds follow, Fambot works the skill in order: (1) Note which child has which book and its due day; (2) Put returning books into the bring-list the evening before; (3) Keep library books in one home location so they can be found; (4) Check whether renewal is possible through the library itself. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (library books must return on a specific weekday or fines and holds follow), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Searching the house at breakfast for a book due that morning — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **The brief names activities instead of an outcome, so the task can be 'busy' forever without ever being done.** Recovery: Rewrite the brief as outcome plus evidence of done; if evidence cannot be named, the task is not ready to delegate.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in library book due dates, that means 'library books must return on a specific weekday or fines and holds follow' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Evidence for library book due dates is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Note which child has which book and its due day.
- [ ] The approval gate held: nothing in library book due dates was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Fambot-specific, applied to library book due dates: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.

## Capability grounding

For library book due dates (library books must return on a specific weekday or fines and holds follow), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
