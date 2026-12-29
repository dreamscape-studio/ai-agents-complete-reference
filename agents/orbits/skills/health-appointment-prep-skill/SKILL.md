---
name: health-appointment-prep-skill
description: "Skill: health appointment list preparation for Orbits — questions, medication list, and records to bring. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: health appointment list preparation — Orbits

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original wording under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill questions, medication list, and records to bring — with Orbits, working through the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- appointment, medication list, questions
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (questions, medication list, and records to bring), inputs (appointment, medication list, questions), surfaces allowed (the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat), and the approval gate.
2. Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (spending, booking, messaging outsiders, or changing another member's commitments). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (prep list in private You space), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for questions, medication list, and records to bring, or the named schedule fires.
- **Never:** spending, booking, messaging outsiders, or changing another member's commitments without your explicit yes; never invent missing inputs.
- **Always:** return prep list in private You space, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before spending, booking, messaging outsiders, or changing another member's commitments. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- prep list in private You space
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- health items start private, always
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: the conflicting free-versus-membership signals; confirm price and period at checkout; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Maya asks Orbits (Bit) to handle questions, medication list, and records to bring, supplying appointment, medication list, questions. Concretely that means the appointment type, provider if fixed, acceptable windows around 2027-03-09, and what may be shared with the provider (name, phone, reason in one line). The agent works read-only/draft-only first and returns a confirmed slot (or two candidate slots) with provider, address/route and preparation notes, and a reminder set — with no diagnosis, triage or treatment advice. Mid-run, the step "Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything" is where Maya checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with prep list in private You space, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Then re-check the promised evidence (prep list in private You space) before closing the run.
- **The slot is booked but preparation (fasting, documents, referral letter) was never captured, so the visit fails.** Recovery: add the preparation checklist from the provider's own instructions and re-confirm before the day. Record the correction against this skill's inputs (appointment, medication list, questions) so the next run starts clean.
- **A reminder fires for a medication/appointment that was changed by the clinician, causing a double dose or missed visit.** Recovery: treat the clinician's latest instruction as source of truth, update the schedule, and note the change date. Re-run only the affected part of questions, medication list, and records to bring, not the whole task, and compare against the first result.
- **Sensitive details are shared with a provider or family member beyond what the booking needs.** Recovery: cut the shared text to the minimum, note what was shared with whom, and keep the rest private. Note it in the run log beside prep list in private You space, with the date it was caught.
- **Known limit bites: Health items start private, always.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — prep list in private You space — checked against the source records, not the agent's summary.
- [ ] Confirmation details (provider, date, time, place) match what you approved, and preparation steps are listed.
- [ ] Nothing medical was inferred or advised; unknowns are marked for the clinician.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- This is scheduling and record-keeping only: no diagnosis, dosage decisions or emergency handling — emergencies and medical decisions go to professionals directly (in this skill: appointment, medication list, questions).
- Health details start private and are shared item by item, never as a whole history by default — applied here to questions, medication list, and records to bring.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in questions, medication list, and records to bring; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: private You events, reminders and lists beside the shared Home; Orbits states it is not a medical provider or emergency service (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [Orbits overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)
