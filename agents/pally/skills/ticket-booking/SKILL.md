---
name: pally-ticket-booking
description: Book tickets where seat, section and fees are explicit. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Event Ticket Booking with Seat Control

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Book tickets where seat, section and fees are explicit. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Name the event, date, acceptable sections and maximum total.
2. Require the seat map position and all fees before approval.
3. Compare the official seller total against any resale or agent total.
4. Demand the ticket delivery method and transfer rules as evidence.

## Message to send

```text
Please handle this: Book tickets where seat, section and fees are explicit. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Pally VIP at $1,000/month or $10,000/year is invitation-only and its current availability is NOT VERIFIED; older $25 Pro and $100 Max listings are discontinued. Do not plan around a tier you cannot buy.

## Evidence of done

Tickets whose section, row and total match your approval. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Fees appearing at the final step; the approved total must be the charged total.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Maya asks Pally to handle book tickets where seat, section and fees are explicit, supplying dates 2027-05-23 to 2027-05-25, 2 travellers, a total ceiling of $186 including taxes/fees, and must-haves (e.g. refundable rate, arrival before 22:00). The agent works read-only/draft-only first and returns two or three options with full delivered totals, cancellation terms and travel times, a recommendation with its trade-off stated, and nothing booked until you approve the exact option. Mid-run, the step "Require the seat map position and all fees before approval" is where Maya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with tickets whose section, row and total match your approval, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (tickets whose section, row and total match your approval) before closing the run.
- **The cheapest headline rate excludes taxes, resort fees or baggage, so the real total breaks the ceiling.** Recovery: re-price every option to its delivered total and re-rank; discard any option whose final total cannot be shown. Record the correction against this skill's inputs (dates 2027-05-23 to 2027-05-25, 2 travellers, a total ceiling of $186 including taxes/fees, and must-haves (e.g. refundable rate, arrival before 22:00)) so the next run starts clean.
- **Times are quoted in the departure city's zone and the arrival lands after the last check-in or connection.** Recovery: restate all times in local time at each end, flag tight connections, and only then ask for approval. Re-run only the affected part of book tickets where seat, section and fees are explicit, not the whole task, and compare against the first result.
- **A confirmation exists but the name, dates or room/flight details differ from what was approved.** Recovery: compare the confirmation against the approved option field by field and get the provider to correct it before travel day. Note it in the run log beside tickets whose section, row and total match your approval, with the date it was caught.
- **Known limit bites: Fees appearing at the final step; the approved total must be the charged total.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — tickets whose section, row and total match your approval — checked against the source records, not the agent's summary.
- [ ] Confirmation number, dates, names and total on the provider record match the approved option exactly.
- [ ] The cancellation deadline is in your calendar with the time zone named.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Passport/ID numbers, full card numbers and loyalty-account passwords stay out of chat; share them only in the provider's own checkout if you choose to book (in this skill: dates 2027-05-23 to 2027-05-25, 2 travellers, a total ceiling of $186 including taxes/fees, and must-haves (e.g. refundable rate, arrival before 22:00)).
- No booking, change or cancellation in your name without approval of the exact total, dates and cancellation terms — applied here to book tickets where seat, section and fees are explicit.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in book tickets where seat, section and fees are explicit; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: web research, web bookings with confirmation, and outbound calls to businesses to change or confirm reservations (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
