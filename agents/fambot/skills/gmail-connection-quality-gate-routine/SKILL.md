---
name: fambot-gmail-connection-quality-gate-routine
description: "Gmail Connection Scope: Quality Gate Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Gmail Connection Scope: Quality Gate Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for quality gate routine work centred on gmail connection scope. Documented basis: the FAQ names Gmail and Google Calendar today; wider scope is NOT VERIFIED. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which mailbox receives school mail
- OAuth scopes requested at connect time
- Mail that must stay out of family processing
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Review scopes on the consent screen before approving
2. Connect the school-mail inbox, not every mailbox you own
3. Test disconnect and reconnect once

## Guardrails specific to this skill
- Design against: Connecting a work mailbox full of unrelated sensitive mail.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Granting OAuth access is a parent decision with scopes read aloud. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Consent-screen scope record with date. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Connecting a work mailbox full of unrelated sensitive mail.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Audit this with me: quality gate routine work centred on gmail connection scope. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Saturday 24 April evening. Change nothing until I say so."

**Run.** For quality gate routine work centred on gmail connection scope, Fambot works the skill in order: (1) Review scopes on the consent screen before approving; (2) Connect the school-mail inbox, not every mailbox you own; (3) Test disconnect and reconnect once. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (quality gate routine work centred on gmail connection scope), plus a plain statement of anything still open. That matches this skill's evidence bar: Consent-screen scope record with date. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Connecting a work mailbox full of unrelated sensitive mail — the named risk for gmail connection scope: quality gate routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Revoking access breaks a routine that depended on it, and the failure is silent until a deadline is missed.** Recovery: Before revoking, list dependent routines; after revoking, run one low-stakes test and watch for the expected report.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in gmail connection scope: quality gate routine, that means 'quality gate routine work centred on gmail connection scope' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] Evidence for gmail connection scope: quality gate routine is present and checked at the source: Consent-screen scope record with date.
- [ ] Inputs for gmail connection scope: quality gate routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in gmail connection scope: quality gate routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Provider app registrations made in your name are inventoried like accounts, with owners and revoke paths.
- Fambot-specific, applied to gmail connection scope: quality gate routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.

## Capability grounding

For gmail connection scope: quality gate routine (quality gate routine work centred on gmail connection scope), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
