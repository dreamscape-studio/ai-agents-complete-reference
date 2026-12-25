---
name: fambot-oauth-scope-review
description: OAuth Scope Review for parents using Fambot's evening text plan and school-email triage. Use when the consent screen asks for access broader than you expected.
---

# OAuth Scope Review

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when the consent screen asks for access broader than you expected.

## Steps
1. Read each requested scope and match it to a documented feature
2. Prefer read-only access where the flow offers a choice
3. Screenshot the granted scopes for your connection register
4. Revoke and reconnect if the scope is wider than the job requires

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Clicking through consent because the beta is free. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Audit this with me: the consent screen asks for access broader than you expected. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Tuesday 23 March at 09:30. Change nothing until I say so."

**Run.** For the consent screen asks for access broader than you expected, Fambot works the skill in order: (1) Read each requested scope and match it to a documented feature; (2) Prefer read-only access where the flow offers a choice; (3) Screenshot the granted scopes for your connection register; (4) Revoke and reconnect if the scope is wider than the job requires. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (the consent screen asks for access broader than you expected), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Clicking through consent because the beta is free — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A connected account is the wrong one (personal vs work/family) and data lands in the wrong place.** Recovery: Name the exact account in the brief and verify the connected identity on the provider page before first use.
- **The brief names activities instead of an outcome, so the task can be 'busy' forever without ever being done.** Recovery: Rewrite the brief as outcome plus evidence of done; if evidence cannot be named, the task is not ready to delegate.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in oauth scope review, that means 'the consent screen asks for access broader than you expected' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Evidence for oauth scope review is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Read each requested scope and match it to a documented feature.
- [ ] The approval gate held: nothing in oauth scope review was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Fambot-specific, applied to oauth scope review: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.

## Capability grounding

For oauth scope review (the consent screen asks for access broader than you expected), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
