---
name: fambot-school-closures-onboarding-routine
description: "School Closure and Delay Alerts: Onboarding Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# School Closure and Delay Alerts: Onboarding Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for onboarding routine work centred on school closure and delay alerts. Documented basis: closures and delays are the highest-stakes digest items. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Official closure channels per school
- Childcare fallback for closure days
- Work notification duties
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Treat digest closure alerts as a prompt to check the official channel
2. Pre-agree childcare fallback before winter
3. Log every closure alert accuracy

## Guardrails specific to this skill
- Design against: A false closure alert causing a missed school day, or the reverse.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Keeping a child home is decided from official sources, not the digest alone. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Closure log matched to official announcements. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A false closure alert causing a missed school day, or the reverse.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Keep on top of this: onboarding routine work centred on school closure and delay alerts. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (the evening before 13 October)."

**Run.** For onboarding routine work centred on school closure and delay alerts, Fambot works the skill in order: (1) Treat digest closure alerts as a prompt to check the official channel; (2) Pre-agree childcare fallback before winter; (3) Log every closure alert accuracy. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (onboarding routine work centred on school closure and delay alerts), plus a plain statement of anything still open. That matches this skill's evidence bar: Closure log matched to official announcements. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **A false closure alert causing a missed school day, or the reverse — the named risk for school closure and delay alerts: onboarding routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A schedule change is detected but the pickup/carpool owner is not the parent who got the push.** Recovery: Route change alerts to the named owner for that day and require acknowledgement for pickup changes.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in school closure and delay alerts: onboarding routine, that means 'onboarding routine work centred on school closure and delay alerts' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Evidence for school closure and delay alerts: onboarding routine is present and checked at the source: Closure log matched to official announcements.
- [ ] Inputs for school closure and delay alerts: onboarding routine were confirmed before starting, in particular: Official closure channels per school.
- [ ] The approval gate held: nothing in school closure and delay alerts: onboarding routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.
- Custody or pickup-authorisation changes are confirmed by the parent directly with the school, not via the plan.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Fambot-specific, applied to school closure and delay alerts: onboarding routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.

## Capability grounding

For school closure and delay alerts: onboarding routine (onboarding routine work centred on school closure and delay alerts), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
