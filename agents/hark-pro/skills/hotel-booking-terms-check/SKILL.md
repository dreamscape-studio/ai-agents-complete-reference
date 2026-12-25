---
name: hark-pro-hotel-booking-terms-check
description: Check hotel terms that matter — cancellation, resort fees, check-in — before Handoff confirms.
---

# Hotel Booking Terms Check (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Check hotel terms that matter — cancellation, resort fees, check-in — before Handoff confirms.

## Hark surface
Handoff booking. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. State guests, bed needs, arrival time and accessibility requirements
2. Surface total price including taxes and property fees
3. Record the free-cancellation deadline as a calendar reminder

## Approval gate
Confirming a prepaid or non-refundable rate. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Confirmation number, total, cancellation deadline, property contact. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
A low nightly rate hiding mandatory property fees. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Concrete case: a two-leg trip with one tight connection, a latest acceptable arrival the same evening, and a traveller who would rather pay a modest fare difference than risk an overnight misconnect.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

You state the outcome in one sentence — "Check hotel terms that matter — cancellation, resort fees, check-in — before Handoff confirms." — plus the bounds: $90 ceiling where spend applies, decision today, nothing committed after Friday without a fresh yes.

Hark Pro works the reversible steps first — in this skill that includes: surface total price including taxes and property fees. It reports options and evidence before any committing step, not after.

Approval moment: Confirming a prepaid or non-refundable rate. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Confirmation number, total, cancellation deadline, property contact. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** A low nightly rate hiding mandatory property fees. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Timezone or date-line slip.** Departure/arrival times are read in the wrong zone and the plan breaks by hours. Recovery: restate every leg in local time at each airport with the date spelled out, and re-check connections against minimum connect times before approving.
- **Stale fare or seat quoted as live.** Availability moved between the search and your approval, so the option you approved no longer exists at that price. Recovery: require a time-stamped re-quote with total price and fare rules before any payment, and treat every earlier number as expired.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: confirmation number, total, cancellation deadline, property contact.
- [ ] Approval gate respected: confirming a prepaid or non-refundable rate. Confirm the approval you gave matches what was actually executed.
- [ ] Cancellation/refund terms for what was bought are recorded next to the reference.
- [ ] A live booking reference exists in the carrier/hotel system and matches the approved dates, names and total.
- [ ] Every leg shows local times with dates, and connection margins are explicit.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- If the carrier or hotel owes a free change (delay, cancellation, overbooking), that route is exhausted before any new money is spent.
- No ticket, room or transfer is paid for until the total price, fare/room rules and cancellation terms are shown and approved; a screenshot of a search result is not a booking.
- Passport, visa and payment-document numbers are never pasted into chat; document readiness is checked by expiry dates and names, not by sharing the documents.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Handoff booking. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: the country availability list is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
