---
name: babysitter-coordination-beyond-household
description: "Babysitter Coordination Beyond Household skill."
---

# Babysitter Coordination Beyond Household — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for coordinating a babysitter's availability and instructions. Documented basis: coordination beyond the household. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

sitter, dates, children routine, emergency contacts. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Agree what may be shared** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Confirm availability and rate** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Share routine and emergency plan** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Confirm arrival and payment owner** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

a booked sitter with clear instructions. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Child safety decisions stay with parents/guardians, always. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, coordinate babysitter availability for [dates] with [sitter], sharing only [approved details], and report back before confirming.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Priya asks Orbits (Bit) to handle coordinating a babysitter's availability and instructions, supplying sitter, dates, children routine, emergency contacts. Concretely that means the appointment type, provider if fixed, acceptable windows around 2027-05-17, and what may be shared with the provider (name, phone, reason in one line). The agent works read-only/draft-only first and returns a confirmed slot (or two candidate slots) with provider, address/route and preparation notes, and a reminder set — with no diagnosis, triage or treatment advice. Mid-run, the step "Confirm availability and rate — do this in Orbits/Bit and confirm the result in the app before moving on" is where Priya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with a booked sitter with clear instructions, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The slot is booked but preparation (fasting, documents, referral letter) was never captured, so the visit fails.** Recovery: add the preparation checklist from the provider's own instructions and re-confirm before the day. Re-run only the affected part of coordinating a babysitter's availability and instructions, not the whole task, and compare against the first result.
- **A reminder fires for a medication/appointment that was changed by the clinician, causing a double dose or missed visit.** Recovery: treat the clinician's latest instruction as source of truth, update the schedule, and note the change date. Note it in the run log beside a booked sitter with clear instructions, with the date it was caught.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (a booked sitter with clear instructions) before closing the run.
- **Sensitive details are shared with a provider or family member beyond what the booking needs.** Recovery: cut the shared text to the minimum, note what was shared with whom, and keep the rest private. Record the correction against this skill's inputs (sitter, dates, children routine, emergency contacts) so the next run starts clean.
- **Known limit bites: Child safety decisions stay with parents/guardians, always.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — a booked sitter with clear instructions — checked against the source records, not the agent's summary.
- [ ] Confirmation details (provider, date, time, place) match what you approved, and preparation steps are listed.
- [ ] Nothing medical was inferred or advised; unknowns are marked for the clinician.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- This is scheduling and record-keeping only: no diagnosis, dosage decisions or emergency handling — emergencies and medical decisions go to professionals directly (in this skill: sitter, dates, children routine, emergency contacts).
- Health details start private and are shared item by item, never as a whole history by default — applied here to coordinating a babysitter's availability and instructions.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in coordinating a babysitter's availability and instructions; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: private You events, reminders and lists beside the shared Home; Orbits states it is not a medical provider or emergency service (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
