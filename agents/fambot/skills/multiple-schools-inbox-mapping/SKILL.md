---
name: fambot-multiple-schools-inbox-mapping
description: Multiple Schools Inbox Mapping for parents using Fambot's evening text plan and school-email triage. Use when children attend different schools whose emails use different formats and senders.
---

# Multiple Schools Inbox Mapping

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when children attend different schools whose emails use different formats and senders.

## Steps
1. List each school, its sending addresses, and which parent receives its mail
2. Confirm the connected inbox actually receives every school's messages
3. Spot-check that each school's items appear in the digest during week one
4. Record which school uses paper notes that email will never capture

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Assuming one connected inbox covers a school that writes to the other parent. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Work this inbox/thread for me: children attend different schools whose emails use different formats and senders. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by Sunday 11 April, before 19:00."

**Run.** For children attend different schools whose emails use different formats and senders, Fambot works the skill in order: (1) List each school, its sending addresses, and which parent receives its mail; (2) Confirm the connected inbox actually receives every school's messages; (3) Spot-check that each school's items appear in the digest during week one; (4) Record which school uses paper notes that email will never capture. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (children attend different schools whose emails use different formats and senders), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Assuming one connected inbox covers a school that writes to the other parent — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in multiple schools inbox mapping, that means 'children attend different schools whose emails use different formats and senders' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Confirm no thread was archived, muted, or labelled beyond the rules you approved.
- [ ] Evidence for multiple schools inbox mapping is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: List each school, its sending addresses, and which parent receives its mail.
- [ ] The approval gate held: nothing in multiple schools inbox mapping was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Unsubscribe/archive rules are reviewed before they silently swallow a sender you need.
- Do not widen mailbox/channel access to solve one thread; narrowest scope, read-only first where offered.
- Fambot-specific, applied to multiple schools inbox mapping: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.

## Capability grounding

For multiple schools inbox mapping (children attend different schools whose emails use different formats and senders), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
