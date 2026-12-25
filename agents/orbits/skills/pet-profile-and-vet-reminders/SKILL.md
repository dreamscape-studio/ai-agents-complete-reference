---
name: pet-profile-and-vet-reminders
description: "Pet Profile And Vet Reminders skill."
---

# Pet Profile And Vet Reminders — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for keeping vet, vaccine and care dates current for each pet. Documented basis: pet profiles and care reminders. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

pet, breed, age, vet, vaccine dates. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Verify dates from vet record** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Set vaccine and checkup reminders** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Assign who takes the pet** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Log outcomes** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

pet care that does not rely on memory. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Verify medical details with the vet; Bit is a reminder layer. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, create a pet profile from these details and propose vet and vaccine reminders for my approval.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Karim asks Orbits (Bit) to handle keeping vet, vaccine and care dates current for each pet, supplying pet, breed, age, vet, vaccine dates. Concretely that means the appointment type, provider if fixed, acceptable windows around 2027-04-16, and what may be shared with the provider (name, phone, reason in one line). The agent works read-only/draft-only first and returns a confirmed slot (or two candidate slots) with provider, address/route and preparation notes, and a reminder set — with no diagnosis, triage or treatment advice. Mid-run, the step "Set vaccine and checkup reminders — do this in Orbits/Bit and confirm the result in the app before moving on" is where Karim checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with pet care that does not rely on memory, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The slot is booked but preparation (fasting, documents, referral letter) was never captured, so the visit fails.** Recovery: add the preparation checklist from the provider's own instructions and re-confirm before the day. Record the correction against this skill's inputs (pet, breed, age, vet, vaccine dates) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of keeping vet, vaccine and care dates current for each pet, not the whole task, and compare against the first result.
- **A reminder fires for a medication/appointment that was changed by the clinician, causing a double dose or missed visit.** Recovery: treat the clinician's latest instruction as source of truth, update the schedule, and note the change date. Note it in the run log beside pet care that does not rely on memory, with the date it was caught.
- **Sensitive details are shared with a provider or family member beyond what the booking needs.** Recovery: cut the shared text to the minimum, note what was shared with whom, and keep the rest private. Then re-check the promised evidence (pet care that does not rely on memory) before closing the run.
- **Known limit bites: Verify medical details with the vet; Bit is a reminder layer.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — pet care that does not rely on memory — checked against the source records, not the agent's summary.
- [ ] Confirmation details (provider, date, time, place) match what you approved, and preparation steps are listed.
- [ ] Nothing medical was inferred or advised; unknowns are marked for the clinician.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- This is scheduling and record-keeping only: no diagnosis, dosage decisions or emergency handling — emergencies and medical decisions go to professionals directly (in this skill: pet, breed, age, vet, vaccine dates).
- Health details start private and are shared item by item, never as a whole history by default — applied here to keeping vet, vaccine and care dates current for each pet.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in keeping vet, vaccine and care dates current for each pet; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: private You events, reminders and lists beside the shared Home; Orbits states it is not a medical provider or emergency service (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
