---
name: fambot-data-retention-questions
description: Data Retention Questions for parents using Fambot's evening text plan and school-email triage. Use when you want retention answers before the first digest, not after a year.
---

# Data Retention Questions

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when you want retention answers before the first digest, not after a year.

## Steps
1. Ask what is retained, where, and for how long, using official pages first
2. Confirm disconnect and delete paths exist and what they cover
3. Write down unanswered questions as NOT VERIFIED rather than guessing
4. Set a calendar reminder to re-ask when beta ends

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Accepting a marketing sentence as a retention policy. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Audit this with me: you want retention answers before the first digest, not after a year. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by the evening before 19 March. Change nothing until I say so."

**Run.** For you want retention answers before the first digest, not after a year, Fambot works the skill in order: (1) Ask what is retained, where, and for how long, using official pages first; (2) Confirm disconnect and delete paths exist and what they cover; (3) Write down unanswered questions as NOT VERIFIED rather than guessing; (4) Set a calendar reminder to re-ask when beta ends. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (you want retention answers before the first digest, not after a year), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Accepting a marketing sentence as a retention policy — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Permissions granted for a trial are never revisited after the trial ends.** Recovery: Put a review date on every new connection; trial access expires by decision, not by forgetting.
- **A false alarm or duplicate trains both parents to ignore the plan, and a real deadline is then missed.** Recovery: Log false alarms and duplicates with dates, tune the digest, and report repeat extraction errors as beta feedback with the source example.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in data retention questions, that means 'you want retention answers before the first digest, not after a year' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] Evidence for data retention questions is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Ask what is retained, where, and for how long, using official pages first.
- [ ] The approval gate held: nothing in data retention questions was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Provider app registrations made in your name are inventoried like accounts, with owners and revoke paths.
- Least privilege is the default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Fambot-specific, applied to data retention questions: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.

## Capability grounding

For data retention questions (you want retention answers before the first digest, not after a year), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
