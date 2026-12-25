---
name: fambot-exit-and-export-planning
description: Exit and Export Planning for parents using Fambot's evening text plan and school-email triage. Use when beta services can change price, features, or shut down.
---

# Exit and Export Planning

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when beta services can change price, features, or shut down.

## Steps
1. Keep critical dates and contacts in your own calendar and notes
2. List connected accounts and revocation steps in a family register
3. Copy open tasks out monthly; built-in export is NOT VERIFIED
4. Decide in advance what change would make you leave

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Discovering lock-in only when the paid tier arrives. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Audit this with me: beta services can change price, features, or shut down. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Friday 04 June evening. Change nothing until I say so."

**Run.** For beta services can change price, features, or shut down, Fambot works the skill in order: (1) Keep critical dates and contacts in your own calendar and notes; (2) List connected accounts and revocation steps in a family register; (3) Copy open tasks out monthly; built-in export is NOT VERIFIED; (4) Decide in advance what change would make you leave. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (beta services can change price, features, or shut down), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Discovering lock-in only when the paid tier arrives — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Revoking access breaks a routine that depended on it, and the failure is silent until a deadline is missed.** Recovery: Before revoking, list dependent routines; after revoking, run one low-stakes test and watch for the expected report.
- **A summary drops a clause, number, or deadline that changes the meaning.** Recovery: Spot-check every number, date, and obligation in the summary against the source text.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in exit and export planning, that means 'beta services can change price, features, or shut down' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Evidence for exit and export planning is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Keep critical dates and contacts in your own calendar and notes.
- [ ] The approval gate held: nothing in exit and export planning was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Least privilege is the default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Fambot-specific, applied to exit and export planning: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Documents containing IDs, financial, health, or children's details get minimum-necessary sharing and named recipients only.

## Capability grounding

For exit and export planning (beta services can change price, features, or shut down), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
