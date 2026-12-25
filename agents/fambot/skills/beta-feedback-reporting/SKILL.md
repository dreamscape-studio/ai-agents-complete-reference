---
name: fambot-beta-feedback-reporting
description: Beta Feedback Reporting for parents using Fambot's evening text plan and school-email triage. Use when a digest item was wrong and the beta team needs a usable report.
---

# Beta Feedback Reporting

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when a digest item was wrong and the beta team needs a usable report.

## Steps
1. Capture the date, the digest line, and what the source email actually said
2. State the impact plainly: missed slip, wrong time, duplicate event
3. Remove other families' or children's unnecessary details before sending
4. Log whether the same error repeats the following week

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Sending 'it was wrong' with no example anyone can debug. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Audit this with me: a digest item was wrong and the beta team needs a usable report. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by the evening before 28 January. Change nothing until I say so."

**Run.** For a digest item was wrong and the beta team needs a usable report, Fambot works the skill in order: (1) Capture the date, the digest line, and what the source email actually said; (2) State the impact plainly: missed slip, wrong time, duplicate event; (3) Remove other families' or children's unnecessary details before sending; (4) Log whether the same error repeats the following week. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (a digest item was wrong and the beta team needs a usable report), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Sending 'it was wrong' with no example anyone can debug — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Permissions granted for a trial are never revisited after the trial ends.** Recovery: Put a review date on every new connection; trial access expires by decision, not by forgetting.
- **The deadline is extracted but the paper copy is lost, unsigned, or still in the school bag, so surfacing did not equal handling.** Recovery: Record where the physical item is, stage the signing moment the evening before, and check off only once it is in the bag.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in beta feedback reporting, that means 'a digest item was wrong and the beta team needs a usable report' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Evidence for beta feedback reporting is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Capture the date, the digest line, and what the source email actually said.
- [ ] The approval gate held: nothing in beta feedback reporting was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Provider app registrations made in your name are inventoried like accounts, with owners and revoke paths.
- Least privilege is the default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Fambot-specific, applied to beta feedback reporting: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.

## Capability grounding

For beta feedback reporting (a digest item was wrong and the beta team needs a usable report), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
