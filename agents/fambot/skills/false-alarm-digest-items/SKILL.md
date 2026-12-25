---
name: fambot-false-alarm-digest-items
description: False Alarm Digest Items for parents using Fambot's evening text plan and school-email triage. Use when the digest flags an action that turns out not to apply to your child.
---

# False Alarm Digest Items

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when the digest flags an action that turns out not to apply to your child.

## Steps
1. Trace the item to its source email and find why it matched your family
2. Note whether it named another class, grade, or sibling
3. Reply or report the mismatch so the pattern can improve
4. Keep acting on ambiguous items until the false-alarm rate is measured

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Ignoring a whole category of alerts after one false alarm. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Watch this for me: the digest flags an action that turns out not to apply to your child. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on the evening before 19 May or when I say stop. Quiet hours always apply."

**Run.** For the digest flags an action that turns out not to apply to your child, Fambot works the skill in order: (1) Trace the item to its source email and find why it matched your family; (2) Note whether it named another class, grade, or sibling; (3) Reply or report the mismatch so the pattern can improve; (4) Keep acting on ambiguous items until the false-alarm rate is measured. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (the digest flags an action that turns out not to apply to your child), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Ignoring a whole category of alerts after one false alarm — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **The deadline is extracted but the paper copy is lost, unsigned, or still in the school bag, so surfacing did not equal handling.** Recovery: Record where the physical item is, stage the signing moment the evening before, and check off only once it is in the bag.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in false alarm digest items, that means 'the digest flags an action that turns out not to apply to your child' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for false alarm digest items is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Trace the item to its source email and find why it matched your family.
- [ ] The approval gate held: nothing in false alarm digest items was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Alert channels respect the same quiet hours as every other proactive message.
- Fambot-specific, applied to false alarm digest items: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.

## Capability grounding

For false alarm digest items (the digest flags an action that turns out not to apply to your child), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
