---
name: hark-pro-project-brief-for-travel
description: Frame a trip as a Hark Project so research, bookings and changes stay in one thread of record.
---

# Project Brief For Travel (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Frame a trip as a Hark Project so research, bookings and changes stay in one thread of record.

## Hark surface
Projects. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. State travellers, date flexibility, hard constraints and the budget split between transport, lodging and activities
2. Decide which bookings Hark may prepare versus complete
3. Keep a single itinerary summary updated after every change

## Approval gate
Each payment and each non-refundable booking, separately. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Itinerary with confirmation codes, totals, cancellation deadlines and links. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Letting a cheap first leg force expensive later legs; price the whole trip before booking any part. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a two-leg trip with one tight connection, a latest acceptable arrival the same evening, and a traveller who would rather pay a modest fare difference than risk an overnight misconnect.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The ask, stated plainly: "Frame a trip as a Hark Project so research, bookings and changes stay in one thread of record." — with a ceiling of $90 where money is involved, a decision needed before the next departure board update, and Tuesday as the hard deadline.

Hark Pro works the reversible steps first — in this skill that includes: decide which bookings Hark may prepare versus complete. It reports options and evidence before any committing step, not after.

Approval moment: Each payment and each non-refundable booking, separately. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Itinerary with confirmation codes, totals, cancellation deadlines and links. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Letting a cheap first leg force expensive later legs; price the whole trip before booking any part. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Stale fare or seat quoted as live.** Availability moved between the search and your approval, so the option you approved no longer exists at that price. Recovery: require a time-stamped re-quote with total price and fare rules before any payment, and treat every earlier number as expired.
- **Duplicate or orphaned booking.** A replacement is bought while the original (or the carrier's free rebooking) is still valid, leaving two tickets and one refund fight. Recovery: confirm in the carrier's system which single reference is live, cancel the duplicate inside its free window if one exists, and keep both references in your own records.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: itinerary with confirmation codes, totals, cancellation deadlines and links.
- [ ] Approval gate respected: each payment and each non-refundable booking, separately. Confirm the approval you gave matches what was actually executed.
- [ ] A live booking reference exists in the carrier/hotel system and matches the approved dates, names and total.
- [ ] Every leg shows local times with dates, and connection margins are explicit.
- [ ] Cancellation/refund terms for what was bought are recorded next to the reference.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Passport, visa and payment-document numbers are never pasted into chat; document readiness is checked by expiry dates and names, not by sharing the documents.
- If the carrier or hotel owes a free change (delay, cancellation, overbooking), that route is exhausted before any new money is spent.
- No ticket, room or transfer is paid for until the total price, fare/room rules and cancellation terms are shown and approved; a screenshot of a search result is not a booking.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Projects. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: independent verification of computer-use performance claims is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
