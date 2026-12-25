---
name: fambot-disconnect-and-delete-drill
description: Disconnect and Delete Drill for parents using Fambot's evening text plan and school-email triage. Use when you want proof you can leave before you depend on the service.
---

# Disconnect and Delete Drill

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when you want proof you can leave before you depend on the service.

## Steps
1. Find the disconnect path in account settings before you need it
2. Read what deletion covers and what the 30-day provider deletion claim means
3. Export or copy your own task lists first, since export tooling is NOT VERIFIED
4. Practise revoking one integration and reconnecting it cleanly

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Discovering the exit path during a privacy scare instead of before. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Audit this with me: you want proof you can leave before you depend on the service. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by the evening before 18 March. Change nothing until I say so."

**Run.** For you want proof you can leave before you depend on the service, Fambot works the skill in order: (1) Find the disconnect path in account settings before you need it; (2) Read what deletion covers and what the 30-day provider deletion claim means; (3) Export or copy your own task lists first, since export tooling is NOT VERIFIED; (4) Practise revoking one integration and reconnecting it cleanly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (you want proof you can leave before you depend on the service), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Discovering the exit path during a privacy scare instead of before — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A connected account is the wrong one (personal vs work/family) and data lands in the wrong place.** Recovery: Name the exact account in the brief and verify the connected identity on the provider page before first use.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in disconnect and delete drill, that means 'you want proof you can leave before you depend on the service' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Evidence for disconnect and delete drill is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Find the disconnect path in account settings before you need it.
- [ ] The approval gate held: nothing in disconnect and delete drill was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Fambot-specific, applied to disconnect and delete drill: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.

## Capability grounding

For disconnect and delete drill (you want proof you can leave before you depend on the service), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
