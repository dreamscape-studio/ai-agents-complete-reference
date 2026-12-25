---
name: pally-hotel-booking-research
description: Research and book lodging without surrendering the final choice. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Hotel Booking Research and Approval

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Research and book lodging without surrendering the final choice. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Fix dates, occupancy, must-haves and total budget including taxes.
2. Compare agent-arranged totals against booking direct with the hotel.
3. Check cancellation deadline and refund terms before approval.
4. Require the confirmation number and the property's own record to match.

## Message to send

```text
Please handle this: Research and book lodging without surrendering the final choice. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Trusted Pals coordination with other users' Pally assistants is documented. Coordination shares plans across people, so agree what may be shared before the assistants start negotiating on your behalf.

## Evidence of done

A verified confirmation whose terms you read before paying. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Non-refundable rates presented as savings; the cancellation term is part of the price.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Tom asks Pally to handle research and book lodging without surrendering the final choice, supplying dates 2027-04-04 to 2027-04-06, 5 travellers, a total ceiling of $225 including taxes/fees, and must-haves (e.g. refundable rate, arrival before 22:00). The agent works read-only/draft-only first and returns two or three options with full delivered totals, cancellation terms and travel times, a recommendation with its trade-off stated, and nothing booked until you approve the exact option. Mid-run, the step "Compare agent-arranged totals against booking direct with the hotel" is where Tom checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with verified confirmation whose terms you read before paying, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The cheapest headline rate excludes taxes, resort fees or baggage, so the real total breaks the ceiling.** Recovery: re-price every option to its delivered total and re-rank; discard any option whose final total cannot be shown. Note it in the run log beside verified confirmation whose terms you read before paying, with the date it was caught.
- **Times are quoted in the departure city's zone and the arrival lands after the last check-in or connection.** Recovery: restate all times in local time at each end, flag tight connections, and only then ask for approval. Then re-check the promised evidence (verified confirmation whose terms you read before paying) before closing the run.
- **A confirmation exists but the name, dates or room/flight details differ from what was approved.** Recovery: compare the confirmation against the approved option field by field and get the provider to correct it before travel day. Record the correction against this skill's inputs (dates 2027-04-04 to 2027-04-06, 5 travellers, a total ceiling of $225 including taxes/fees, and must-haves (e.g. refundable rate, arrival before 22:00)) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of research and book lodging without surrendering the final choice, not the whole task, and compare against the first result.
- **Known limit bites: Non-refundable rates presented as savings; the cancellation term is part of the price.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — verified confirmation whose terms you read before paying — checked against the source records, not the agent's summary.
- [ ] Confirmation number, dates, names and total on the provider record match the approved option exactly.
- [ ] The cancellation deadline is in your calendar with the time zone named.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Passport/ID numbers, full card numbers and loyalty-account passwords stay out of chat; share them only in the provider's own checkout if you choose to book (in this skill: dates 2027-04-04 to 2027-04-06, 5 travellers, a total ceiling of $225 including taxes/fees, and must-haves (e.g. refundable rate, arrival before 22:00)).
- No booking, change or cancellation in your name without approval of the exact total, dates and cancellation terms — applied here to research and book lodging without surrendering the final choice.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in research and book lodging without surrendering the final choice; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: web research, web bookings with confirmation, and outbound calls to businesses to change or confirm reservations (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
