---
name: fambot-subprocessor-review
description: Subprocessor Review for parents using Fambot's evening text plan and school-email triage. Use when family email details go to named AI and delivery providers.
---

# Subprocessor Review

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when family email details go to named AI and delivery providers.

## Steps
1. Note the named providers: OpenAI, Anthropic, Google, Twilio or Linq, Azure or Google Cloud hosting
2. Check the stated no-sale and no-training commitments on the Trust and Safety page
3. Record the 30-day provider deletion claim and that independent audit is NOT VERIFIED
4. Re-check the subprocessor list when pricing or terms change

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Assuming 'AI assistant' means data stays in one place. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Set this up as a persistent task: family email details go to named AI and delivery providers. One-sentence outcome, deadline Monday 03 May, before 21:00, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For family email details go to named AI and delivery providers, Fambot works the skill in order: (1) Note the named providers: OpenAI, Anthropic, Google, Twilio or Linq, Azure or Google Cloud hosting; (2) Check the stated no-sale and no-training commitments on the Trust and Safety page; (3) Record the 30-day provider deletion claim and that independent audit is NOT VERIFIED; (4) Re-check the subprocessor list when pricing or terms change. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (family email details go to named AI and delivery providers), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Assuming 'AI assistant' means data stays in one place — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A checkpoint summary omits the one decision that was still open, so work resumes on a false premise.** Recovery: Checkpoints list open decisions explicitly, even when the list is 'none'.
- **Deletion is assumed complete when only the app connection was removed, while retained data or backups persist.** Recovery: Separate disconnect, data deletion, and account deletion; request each explicitly and keep written confirmation with dates.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in subprocessor review, that means 'family email details go to named AI and delivery providers' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm cost/credits used by this task type were recorded against the ceiling.
- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Evidence for subprocessor review is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Note the named providers: OpenAI, Anthropic, Google, Twilio or Linq, Azure or Google Cloud hosting.
- [ ] The approval gate held: nothing in subprocessor review was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Cost per task type is reported during the first two weeks; vague metering is where surprise bills come from.
- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.
- A standing rule created by one task is reviewed before it governs the next ten.
- Fambot-specific, applied to subprocessor review: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.

## Capability grounding

For subprocessor review (family email details go to named AI and delivery providers), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
