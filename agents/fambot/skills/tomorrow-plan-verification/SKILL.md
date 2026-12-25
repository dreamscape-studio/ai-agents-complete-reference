---
name: fambot-tomorrow-plan-verification
description: Tomorrow Plan Verification for parents using Fambot's evening text plan and school-email triage. Use when the digest is a claim about tomorrow that deserves a spot-check.
---

# Tomorrow Plan Verification

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when the digest is a claim about tomorrow that deserves a spot-check.

## Steps
1. Pick the highest-stakes item and verify it against the source email or calendar
2. Confirm times against the calendar event, not the digest summary alone
3. Check that checked-off items really are done, not just dismissed
4. Note any mismatch in a beta feedback log with the date it happened

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Verifying everything nightly, which recreates the manual work Fambot replaces. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Set this up as a persistent task: the digest is a claim about tomorrow that deserves a spot-check. One-sentence outcome, deadline Wednesday 22 September at 09:15, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For the digest is a claim about tomorrow that deserves a spot-check, Fambot works the skill in order: (1) Pick the highest-stakes item and verify it against the source email or calendar; (2) Confirm times against the calendar event, not the digest summary alone; (3) Check that checked-off items really are done, not just dismissed; (4) Note any mismatch in a beta feedback log with the date it happened. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (the digest is a claim about tomorrow that deserves a spot-check), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Verifying everything nightly, which recreates the manual work Fambot replaces — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Parallel or queued tasks collide on the same file, account, or recipient and overwrite each other's state.** Recovery: Give each task exclusive scope (paths, accounts, recipients) and a single integration point that merges results in order.
- **The deadline is extracted but the paper copy is lost, unsigned, or still in the school bag, so surfacing did not equal handling.** Recovery: Record where the physical item is, stage the signing moment the evening before, and check off only once it is in the bag.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in tomorrow plan verification, that means 'the digest is a claim about tomorrow that deserves a spot-check' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Check the attached evidence at its source (link, diff, receipt), not the task's own summary of itself.
- [ ] Evidence for tomorrow plan verification is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Pick the highest-stakes item and verify it against the source email or calendar.
- [ ] The approval gate held: nothing in tomorrow plan verification was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.
- A standing rule created by one task is reviewed before it governs the next ten.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.
- Fambot-specific, applied to tomorrow plan verification: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.

## Capability grounding

For tomorrow plan verification (the digest is a claim about tomorrow that deserves a spot-check), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
