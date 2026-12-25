---
name: cleaner-visit-coordination
description: "Cleaner Visit Coordination skill."
---

# Cleaner Visit Coordination — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for scheduling cleaner visits around household life. Documented basis: cleaning service requests. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

frequency, scope, access, supplies, pets. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Define scope per visit** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Agree access method privately** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Note pet instructions** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Review quality after each visit** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

cleaning that happens without weekly renegotiation. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Access codes and keys need a deliberate security decision. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, coordinate cleaner visits [frequency] with scope [details]; confirm price and access plan with me first.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Tom asks Orbits (Bit) to handle scheduling cleaner visits around household life, supplying frequency, scope, access, supplies, pets. Concretely that means the job in one paragraph, property/access constraints, preferred windows around 2027-02-14, and a budget ceiling of $97 for quotes. The agent works read-only/draft-only first and returns comparable quotes (scope, price, timing, warranty) from named providers, a recommendation, and no booking or deposit before your approval. Mid-run, the step "Agree access method privately — do this in Orbits/Bit and confirm the result in the app before moving on" is where Tom checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with cleaning that happens without weekly renegotiation, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **Quotes are not comparable: one excludes parts, disposal or the call-out fee.** Recovery: normalise every quote to the same scope checklist and ask each provider to confirm exclusions in writing. Note it in the run log beside cleaning that happens without weekly renegotiation, with the date it was caught.
- **The provider is booked but access details (gate, parking, who is home) were never agreed, so the visit fails.** Recovery: confirm access and contact route the day before, and record them with the booking. Then re-check the promised evidence (cleaning that happens without weekly renegotiation) before closing the run.
- **Extra work is 'found' on site and priced under time pressure.** Recovery: pause, get the extra scope and price in writing, and approve separately — the original approval does not stretch. Record the correction against this skill's inputs (frequency, scope, access, supplies, pets) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of scheduling cleaner visits around household life, not the whole task, and compare against the first result.
- **Known limit bites: Access codes and keys need a deliberate security decision.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — cleaning that happens without weekly renegotiation — checked against the source records, not the agent's summary.
- [ ] Written quote scope matches the work done, and the invoice total matches the approved figure.
- [ ] Warranty/guarantee terms and the provider's contact route are recorded with the job.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Home access details (codes, keys, alarm) are shared only with the booked provider, only when needed, and rotated/removed afterwards where possible (in this skill: frequency, scope, access, supplies, pets).
- Deposits and payments follow the agreed scope in writing; no payment for unapproved extras — applied here to scheduling cleaner visits around household life.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in scheduling cleaner visits around household life; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores and records, with Bit by app chat, direct text or family group chat (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
