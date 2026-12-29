---
name: fambot-carpool-exit-routine
description: "Carpool Change Coordination: Exit Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Carpool Change Coordination: Exit Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for exit routine work centred on carpool change coordination. Documented basis: pickup and carpool changes need parent-to-parent confirmation. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Carpool families and contact details
- Seat and booster requirements
- Change notification habit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Confirm changes directly with the other family
2. Update the shared plan after confirming
3. Keep emergency contacts current

## Guardrails specific to this skill
- Design against: A child waiting because a change lived only in a digest.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Pickup changes are confirmed between adults, never assumed. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Carpool roster with confirmed changes. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A child waiting because a change lived only in a digest.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Watch this for me: exit routine work centred on carpool change coordination. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Wednesday 08 September, before 19:00 or when I say stop. Quiet hours always apply."

**Run.** For exit routine work centred on carpool change coordination, Fambot works the skill in order: (1) Confirm changes directly with the other family; (2) Update the shared plan after confirming; (3) Keep emergency contacts current. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (exit routine work centred on carpool change coordination), plus a plain statement of anything still open. That matches this skill's evidence bar: Carpool roster with confirmed changes. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **A child waiting because a change lived only in a digest — the named risk for carpool change coordination: exit routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in carpool change coordination: exit routine, that means 'exit routine work centred on carpool change coordination' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Evidence for carpool change coordination: exit routine is present and checked at the source: Carpool roster with confirmed changes.
- [ ] Inputs for carpool change coordination: exit routine were confirmed before starting, in particular: Carpool families and contact details.
- [ ] The approval gate held: nothing in carpool change coordination: exit routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Alert channels respect the same quiet hours as every other proactive message.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Fambot-specific, applied to carpool change coordination: exit routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.

## Capability grounding

For carpool change coordination: exit routine (exit routine work centred on carpool change coordination), this skill rests on documented Fambot capability: key dates surfaced ready to add to calendar in one click, a tomorrow/week-ahead family calendar view with check-off and assignment, and schedule-change detection with push notification; calendar sync/update only with permission (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
