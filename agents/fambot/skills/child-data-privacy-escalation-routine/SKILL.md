---
name: fambot-child-data-privacy-escalation-routine
description: "Child Data Privacy Review: Escalation Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Child Data Privacy Review: Escalation Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for escalation routine work centred on child data privacy review. Documented basis: family email and calendar details go to AI providers in the USA, deleted within 30 days per Fambot. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Data types connected (school, routine, health mentions)
- Trust and safety page commitments: no sale, no training, OAuth, encryption
- Subprocessors named and their roles
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Read the trust page before connecting
2. Minimise connected mailboxes to school-relevant ones
3. Re-read after any policy update and note changes

## Guardrails specific to this skill
- Design against: Connecting every family mailbox because setup made it easy.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Expanding connected data about children is a deliberate parent decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Privacy review sheet with dates and open questions. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Connecting every family mailbox because setup made it easy.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Audit this with me: escalation routine work centred on child data privacy review. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Thursday 14 October at 13:45. Change nothing until I say so."

**Run.** For escalation routine work centred on child data privacy review, Fambot works the skill in order: (1) Read the trust page before connecting; (2) Minimise connected mailboxes to school-relevant ones; (3) Re-read after any policy update and note changes. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (escalation routine work centred on child data privacy review), plus a plain statement of anything still open. That matches this skill's evidence bar: Privacy review sheet with dates and open questions. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Connecting every family mailbox because setup made it easy — the named risk for child data privacy review: escalation routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A connected account is the wrong one (personal vs work/family) and data lands in the wrong place.** Recovery: Name the exact account in the brief and verify the connected identity on the provider page before first use.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in child data privacy review: escalation routine, that means 'escalation routine work centred on child data privacy review' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Evidence for child data privacy review: escalation routine is present and checked at the source: Privacy review sheet with dates and open questions.
- [ ] Inputs for child data privacy review: escalation routine were confirmed before starting, in particular: Data types connected (school, routine, health mentions).
- [ ] The approval gate held: nothing in child data privacy review: escalation routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Fambot-specific, applied to child data privacy review: escalation routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.

## Capability grounding

For child data privacy review: escalation routine (escalation routine work centred on child data privacy review), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
