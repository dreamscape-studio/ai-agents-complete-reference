---
name: travel-packing-list-skill
description: "Skill: travel packing list per person for Orbits — packing lists split by person and bag. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: travel packing list per person — Orbits

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original wording under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill packing lists split by person and bag — with Orbits, working through the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- trip, travellers, weather
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (packing lists split by person and bag), inputs (trip, travellers, weather), surfaces allowed (the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat), and the approval gate.
2. Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (spending, booking, messaging outsiders, or changing another member's commitments). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (checked lists per person), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for packing lists split by person and bag, or the named schedule fires.
- **Never:** spending, booking, messaging outsiders, or changing another member's commitments without your explicit yes; never invent missing inputs.
- **Always:** return checked lists per person, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before spending, booking, messaging outsiders, or changing another member's commitments. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- checked lists per person
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- documents and medication stay with the traveller
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: the conflicting free-versus-membership signals; confirm price and period at checkout; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Lena asks Orbits (Bit) to handle packing lists split by person and bag, supplying trip, travellers, weather. Concretely that means dates 2027-03-21 to 2027-03-23, 2 travellers, a total ceiling of $278 including taxes/fees, and must-haves (e.g. refundable rate, arrival before 22:00). The agent works read-only/draft-only first and returns two or three options with full delivered totals, cancellation terms and travel times, a recommendation with its trade-off stated, and nothing booked until you approve the exact option. Mid-run, the step "Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything" is where Lena checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with checked lists per person, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Then re-check the promised evidence (checked lists per person) before closing the run.
- **The cheapest headline rate excludes taxes, resort fees or baggage, so the real total breaks the ceiling.** Recovery: re-price every option to its delivered total and re-rank; discard any option whose final total cannot be shown. Record the correction against this skill's inputs (trip, travellers, weather) so the next run starts clean.
- **Times are quoted in the departure city's zone and the arrival lands after the last check-in or connection.** Recovery: restate all times in local time at each end, flag tight connections, and only then ask for approval. Re-run only the affected part of packing lists split by person and bag, not the whole task, and compare against the first result.
- **A confirmation exists but the name, dates or room/flight details differ from what was approved.** Recovery: compare the confirmation against the approved option field by field and get the provider to correct it before travel day. Note it in the run log beside checked lists per person, with the date it was caught.
- **Known limit bites: Documents and medication stay with the traveller.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — checked lists per person — checked against the source records, not the agent's summary.
- [ ] Confirmation number, dates, names and total on the provider record match the approved option exactly.
- [ ] The cancellation deadline is in your calendar with the time zone named.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Passport/ID numbers, full card numbers and loyalty-account passwords stay out of chat; share them only in the provider's own checkout if you choose to book (in this skill: trip, travellers, weather).
- No booking, change or cancellation in your name without approval of the exact total, dates and cancellation terms — applied here to packing lists split by person and bag.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in packing lists split by person and bag; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: smart travel lists, shared-calendar planning and household email intelligence for confirmations (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [Orbits overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)
