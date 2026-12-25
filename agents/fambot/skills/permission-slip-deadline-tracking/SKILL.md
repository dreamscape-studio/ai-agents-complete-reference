---
name: fambot-permission-slip-deadline-tracking
description: Permission Slip Deadline Tracking for parents using Fambot's evening text plan and school-email triage. Use when a field-trip slip must be signed and returned by a date buried in an email.
---

# Permission Slip Deadline Tracking

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when a field-trip slip must be signed and returned by a date buried in an email.

## Steps
1. Record slip name, child, due date, and where the paper copy physically is
2. Ask Fambot by text what permission slips are open this week and compare with your list
3. Put the signing moment the evening before the due date, not the morning of
4. Check the item off only after the signed slip is in the school bag

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Assuming a surfaced deadline means the slip itself was handled. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: a field-trip slip must be signed and returned by a date buried in an email. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Wednesday 31 March at 17:30)."

**Run.** For a field-trip slip must be signed and returned by a date buried in an email, Fambot works the skill in order: (1) Record slip name, child, due date, and where the paper copy physically is; (2) Ask Fambot by text what permission slips are open this week and compare with your list; (3) Put the signing moment the evening before the due date, not the morning of; (4) Check the item off only after the signed slip is in the school bag. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (a field-trip slip must be signed and returned by a date buried in an email), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Assuming a surfaced deadline means the slip itself was handled — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **An invite goes to the wrong person with a similar name, leaking details and missing the real attendee.** Recovery: Confirm full name and address/domain of every attendee before sending; draft invites for review in the first weeks.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in permission slip deadline tracking, that means 'a field-trip slip must be signed and returned by a date buried in an email' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Evidence for permission slip deadline tracking is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Record slip name, child, due date, and where the paper copy physically is.
- [ ] The approval gate held: nothing in permission slip deadline tracking was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Fambot-specific, applied to permission slip deadline tracking: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Event details about other people (health, school, location) are shared only with named attendees who need them.

## Capability grounding

For permission slip deadline tracking (a field-trip slip must be signed and returned by a date buried in an email), this skill rests on documented Fambot capability: extracting permission slips, RSVPs, sign-up deadlines, early dismissal, theme days and what to wear/bring from school email (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
