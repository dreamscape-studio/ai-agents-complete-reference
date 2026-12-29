---
name: fambot-parent-teacher-reporting-routine
description: "Parent-Teacher Meeting Prep: Reporting Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Parent-Teacher Meeting Prep: Reporting Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for reporting routine work centred on parent-teacher meeting prep. Documented basis: meeting dates and sign-ups arrive by school email. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Sign-up slot deadlines
- Questions per teacher
- Child work samples to review
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Book slots when sign-ups surface, not at the deadline
2. Prepare three questions per teacher
3. Note agreed actions after the meeting

## Guardrails specific to this skill
- Design against: Sign-up slots gone because the email sat buried.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Booking and attending meetings stays with parents. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Meeting notes with agreed actions and dates. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Sign-up slots gone because the email sat buried.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Keep on top of this: reporting routine work centred on parent-teacher meeting prep. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Saturday 09 January, before 17:00)."

**Run.** For reporting routine work centred on parent-teacher meeting prep, Fambot works the skill in order: (1) Book slots when sign-ups surface, not at the deadline; (2) Prepare three questions per teacher; (3) Note agreed actions after the meeting. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (reporting routine work centred on parent-teacher meeting prep), plus a plain statement of anything still open. That matches this skill's evidence bar: Meeting notes with agreed actions and dates. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Sign-up slots gone because the email sat buried — the named risk for parent-teacher meeting prep: reporting routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The deadline is extracted but the paper copy is lost, unsigned, or still in the school bag, so surfacing did not equal handling.** Recovery: Record where the physical item is, stage the signing moment the evening before, and check off only once it is in the bag.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in parent-teacher meeting prep: reporting routine, that means 'reporting routine work centred on parent-teacher meeting prep' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Evidence for parent-teacher meeting prep: reporting routine is present and checked at the source: Meeting notes with agreed actions and dates.
- [ ] Inputs for parent-teacher meeting prep: reporting routine were confirmed before starting, in particular: Questions per teacher.
- [ ] The approval gate held: nothing in parent-teacher meeting prep: reporting routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.
- Custody or pickup-authorisation changes are confirmed by the parent directly with the school, not via the plan.
- Fambot-specific, applied to parent-teacher meeting prep: reporting routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

No documented Fambot capability in [Capabilities](../../capabilities.md) matches 'reporting routine work centred on parent-teacher meeting prep' directly, so treat agent support for this exact workflow as NOT VERIFIED; the safety rules in [Safety and privacy](../../safety-and-privacy.md) still apply. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
