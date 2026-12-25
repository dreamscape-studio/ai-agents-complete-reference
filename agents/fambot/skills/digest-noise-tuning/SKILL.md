---
name: fambot-digest-noise-tuning
description: Digest Noise Tuning for parents using Fambot's evening text plan and school-email triage. Use when the evening plan repeats low-value items until parents stop reading it.
---

# Digest Noise Tuning

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when the evening plan repeats low-value items until parents stop reading it.

## Steps
1. Log which digest lines you acted on for one week
2. Mark lines that were true but useless, such as events already handled
3. Ask by text for fewer repeats of handled items and watch whether it changes
4. Keep safety and deadline items exempt from any noise reduction

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Tuning so aggressively that a real deadline gets suppressed. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Watch this for me: the evening plan repeats low-value items until parents stop reading it. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Wednesday 12 May, before 20:00 or when I say stop. Quiet hours always apply."

**Run.** For the evening plan repeats low-value items until parents stop reading it, Fambot works the skill in order: (1) Log which digest lines you acted on for one week; (2) Mark lines that were true but useless, such as events already handled; (3) Ask by text for fewer repeats of handled items and watch whether it changes; (4) Keep safety and deadline items exempt from any noise reduction. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (the evening plan repeats low-value items until parents stop reading it), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Tuning so aggressively that a real deadline gets suppressed — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The threshold is set on the wrong unit or baseline, so real changes never cross it and noise does.** Recovery: Restate threshold with unit, baseline, and one example that should and should not alert; test both.
- **A recurring charge renews during the watch window because the reminder arrived after the billing date.** Recovery: Set the alert at least one billing cycle early and record the cancel-by date, not just the charge date.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in digest noise tuning, that means 'the evening plan repeats low-value items until parents stop reading it' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Evidence for digest noise tuning is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Log which digest lines you acted on for one week.
- [ ] The approval gate held: nothing in digest noise tuning was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Fambot-specific, applied to digest noise tuning: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.

## Capability grounding

For digest noise tuning (the evening plan repeats low-value items until parents stop reading it), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
