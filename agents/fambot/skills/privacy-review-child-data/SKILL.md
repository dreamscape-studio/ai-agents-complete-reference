---
name: fambot-privacy-review-child-data
description: Privacy Review for Child Data for parents using Fambot's evening text plan and school-email triage. Use when connecting email exposes children's school and routine information.
---

# Privacy Review for Child Data

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when connecting email exposes children's school and routine information.

## Steps
1. Read the Trust and Safety page before connecting, not after
2. List what child data the connected inbox and calendar contain
3. Decide whether a dedicated family inbox reduces exposure versus a personal one
4. Revisit the decision when a child changes school or a new integration appears

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Treating free beta as a reason to skip the privacy read. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Audit this with me: connecting email exposes children's school and routine information. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by the evening before 16 January. Change nothing until I say so."

**Run.** For connecting email exposes children's school and routine information, Fambot works the skill in order: (1) Read the Trust and Safety page before connecting, not after; (2) List what child data the connected inbox and calendar contain; (3) Decide whether a dedicated family inbox reduces exposure versus a personal one; (4) Revisit the decision when a child changes school or a new integration appears. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (connecting email exposes children's school and routine information), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Treating free beta as a reason to skip the privacy read — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Deletion is assumed complete when only the app connection was removed, while retained data or backups persist.** Recovery: Separate disconnect, data deletion, and account deletion; request each explicitly and keep written confirmation with dates.
- **The deadline is extracted but the paper copy is lost, unsigned, or still in the school bag, so surfacing did not equal handling.** Recovery: Record where the physical item is, stage the signing moment the evening before, and check off only once it is in the bag.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in privacy review for child data, that means 'connecting email exposes children's school and routine information' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Evidence for privacy review for child data is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Read the Trust and Safety page before connecting, not after.
- [ ] The approval gate held: nothing in privacy review for child data was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Provider app registrations made in your name are inventoried like accounts, with owners and revoke paths.
- Least privilege is the default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Fambot-specific, applied to privacy review for child data: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.

## Capability grounding

For privacy review for child data (connecting email exposes children's school and routine information), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
