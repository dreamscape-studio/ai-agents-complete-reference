---
name: fambot-beta-feature-caution
description: Beta Feature Caution for parents using Fambot's evening text plan and school-email triage. Use when Fambot launched in September 2026 as a beta, so features and pricing can move.
---

# Beta Feature Caution

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when Fambot launched in September 2026 as a beta, so features and pricing can move.

## Steps
1. Keep your own copy of critical dates outside Fambot during beta
2. Treat any new feature announcement as untested until your family uses it twice
3. Expect integration scope to change; Gmail and Google Calendar are the documented today set
4. Re-read pricing before the paid tier appears rather than assuming beta terms persist

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Building the family's only reminder system on a beta with no fallback. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Watch this for me: fambot launched in September 2026 as a beta, so features and pricing can move. Ceiling is $120 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Tuesday 05 January, before 18:00."

**Run.** For fambot launched in September 2026 as a beta, so features and pricing can move, Fambot works the skill in order: (1) Keep your own copy of critical dates outside Fambot during beta; (2) Treat any new feature announcement as untested until your family uses it twice; (3) Expect integration scope to change; Gmail and Google Calendar are the documented today set; (4) Re-read pricing before the paid tier appears rather than assuming beta terms persist. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of $120 with fees shown separately, plus the source link or receipt, tied to this job (fambot launched in September 2026 as a beta, so features and pricing can move), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Building the family's only reminder system on a beta with no fallback — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A price drop or bill alert fires on a stale or wrong-variant listing, so the 'saving' is not buyable.** Recovery: Open the source, confirm variant, stock, and total at checkout level before acting; log false alerts with dates and tighten the match rule.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in beta feature caution, that means 'fambot launched in September 2026 as a beta, so features and pricing can move' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Confirm the cancel/renewal date is recorded where you will see it before it passes.
- [ ] Evidence for beta feature caution is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Keep your own copy of critical dates outside Fambot during beta.
- [ ] The approval gate held: nothing in beta feature caution was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.
- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Fambot-specific, applied to beta feature caution: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.

## Capability grounding

For beta feature caution (fambot launched in September 2026 as a beta, so features and pricing can move), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
