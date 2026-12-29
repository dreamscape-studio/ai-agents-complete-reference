---
name: fambot-oauth-scopes-documentation-routine
description: "OAuth Scope Review: Documentation Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# OAuth Scope Review: Documentation Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for documentation routine work centred on oauth scope review. Documented basis: connection uses OAuth; scopes define real access. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Scopes requested per service
- Read versus write scope differences
- Revocation path in Google account settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Screenshot or record scopes at consent time
2. Revoke in Google settings once as a drill
3. Reconnect with the same narrow scope

## Guardrails specific to this skill
- Design against: Write scopes granted for a read-only job.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Approving consent screens is done slowly, scope by scope. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Scope record plus revocation drill result. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Write scopes granted for a read-only job.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Audit this with me: documentation routine work centred on oauth scope review. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Monday 25 January evening. Change nothing until I say so."

**Run.** For documentation routine work centred on oauth scope review, Fambot works the skill in order: (1) Screenshot or record scopes at consent time; (2) Revoke in Google settings once as a drill; (3) Reconnect with the same narrow scope. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (documentation routine work centred on oauth scope review), plus a plain statement of anything still open. That matches this skill's evidence bar: Scope record plus revocation drill result. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Write scopes granted for a read-only job — the named risk for oauth scope review: documentation routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Revoking access breaks a routine that depended on it, and the failure is silent until a deadline is missed.** Recovery: Before revoking, list dependent routines; after revoking, run one low-stakes test and watch for the expected report.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in oauth scope review: documentation routine, that means 'documentation routine work centred on oauth scope review' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Evidence for oauth scope review: documentation routine is present and checked at the source: Scope record plus revocation drill result.
- [ ] Inputs for oauth scope review: documentation routine were confirmed before starting, in particular: Scopes requested per service.
- [ ] The approval gate held: nothing in oauth scope review: documentation routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Least privilege is the default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Fambot-specific, applied to oauth scope review: documentation routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.

## Capability grounding

For oauth scope review: documentation routine (documentation routine work centred on oauth scope review), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
