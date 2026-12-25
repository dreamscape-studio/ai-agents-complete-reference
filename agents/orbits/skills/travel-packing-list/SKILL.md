---
name: travel-packing-list
description: "Travel Packing List skill."
---

# Travel Packing List — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for building packing lists per traveller and trip type. Documented basis: travel list quick prompts. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

destination, days, weather, activities, documents. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **List per person** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Add documents and medication checks** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Check weather near departure** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Assign shared items one owner** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

packing without duplicate chargers or missing documents. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Passport and medication checks are human-verified, always. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, build packing lists for [trip] for [people], with shared items assigned and document checks first.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Omar asks Orbits (Bit) to handle building packing lists per traveller and trip type, supplying destination, days, weather, activities, documents. Concretely that means dates 2027-02-05 to 2027-02-07, 3 travellers, a total ceiling of $131 including taxes/fees, and must-haves (e.g. refundable rate, arrival before 22:00). The agent works read-only/draft-only first and returns two or three options with full delivered totals, cancellation terms and travel times, a recommendation with its trade-off stated, and nothing booked until you approve the exact option. Mid-run, the step "Add documents and medication checks — do this in Orbits/Bit and confirm the result in the app before moving on" is where Omar checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with packing without duplicate chargers or missing documents, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The cheapest headline rate excludes taxes, resort fees or baggage, so the real total breaks the ceiling.** Recovery: re-price every option to its delivered total and re-rank; discard any option whose final total cannot be shown. Record the correction against this skill's inputs (destination, days, weather, activities, documents) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of building packing lists per traveller and trip type, not the whole task, and compare against the first result.
- **Times are quoted in the departure city's zone and the arrival lands after the last check-in or connection.** Recovery: restate all times in local time at each end, flag tight connections, and only then ask for approval. Note it in the run log beside packing without duplicate chargers or missing documents, with the date it was caught.
- **A confirmation exists but the name, dates or room/flight details differ from what was approved.** Recovery: compare the confirmation against the approved option field by field and get the provider to correct it before travel day. Then re-check the promised evidence (packing without duplicate chargers or missing documents) before closing the run.
- **Known limit bites: Passport and medication checks are human-verified, always.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — packing without duplicate chargers or missing documents — checked against the source records, not the agent's summary.
- [ ] Confirmation number, dates, names and total on the provider record match the approved option exactly.
- [ ] The cancellation deadline is in your calendar with the time zone named.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Passport/ID numbers, full card numbers and loyalty-account passwords stay out of chat; share them only in the provider's own checkout if you choose to book (in this skill: destination, days, weather, activities, documents).
- No booking, change or cancellation in your name without approval of the exact total, dates and cancellation terms — applied here to building packing lists per traveller and trip type.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in building packing lists per traveller and trip type; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: smart travel lists, shared-calendar planning and household email intelligence for confirmations (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
