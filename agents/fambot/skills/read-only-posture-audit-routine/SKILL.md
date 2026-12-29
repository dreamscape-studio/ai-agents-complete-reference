---
name: fambot-read-only-posture-audit-routine
description: "Read-Only Posture: Audit Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Read-Only Posture: Audit Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for audit routine work centred on read-only posture. Documented basis: Fambot states it does not send email or edit calendars without permission. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Actions you wish it took versus must never take
- Permission prompts you have seen
- Manual steps you accept keeping
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. List every manual step the digest still requires
2. Grant permissions one at a time, if at all
3. Re-review permissions after any beta change

## Guardrails specific to this skill
- Design against: Permission creep during beta feature launches.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Each new permission is a fresh parent decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Permission register with grant dates and reasons. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Permission creep during beta feature launches.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Watch this for me: audit routine work centred on read-only posture. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Monday 15 February, before 19:00 or when I say stop. Quiet hours always apply."

**Run.** For audit routine work centred on read-only posture, Fambot works the skill in order: (1) List every manual step the digest still requires; (2) Grant permissions one at a time, if at all; (3) Re-review permissions after any beta change. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (audit routine work centred on read-only posture), plus a plain statement of anything still open. That matches this skill's evidence bar: Permission register with grant dates and reasons. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Permission creep during beta feature launches — the named risk for read-only posture: audit routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **The threshold is set on the wrong unit or baseline, so real changes never cross it and noise does.** Recovery: Restate threshold with unit, baseline, and one example that should and should not alert; test both.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in read-only posture: audit routine, that means 'audit routine work centred on read-only posture' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for read-only posture: audit routine is present and checked at the source: Permission register with grant dates and reasons.
- [ ] Inputs for read-only posture: audit routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in read-only posture: audit routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Alert channels respect the same quiet hours as every other proactive message.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Fambot-specific, applied to read-only posture: audit routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.

## Capability grounding

For read-only posture: audit routine (audit routine work centred on read-only posture), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
