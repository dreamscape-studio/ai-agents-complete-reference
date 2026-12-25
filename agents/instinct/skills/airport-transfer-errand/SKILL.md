---
name: airport-transfer-errand
description: "Instinct skill: Airport transfer errand. You want ground transport arranged around a flight. Specific transfer-provider coverage is NOT VERIFIED."
---

# Instinct skill: Airport transfer errand

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You want ground transport arranged around a flight. Specific transfer-provider coverage is NOT VERIFIED.

## Inputs to gather first

- Flight number and arrival time
- Passengers and luggage
- Destination address
- Child-seat or accessibility needs

## Workflow

1. Ask Instinct what it can actually book here before assuming coverage
2. Tie pickup to the flight number so delays shift the pickup
3. Require driver contact method, meeting point, and total price including waiting time
4. Keep a taxi fallback you can execute yourself

## Approval gate

Prepaying an unverified provider is the risk; prefer pay-on-arrival or a cancellable booking until trust is earned.

## Evidence of done

Transfer confirmation with meeting point and delay policy, or an honest statement that this is outside coverage

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.
## Worked example

Worked through one real-shaped case: a two-leg trip with one tight connection, a latest acceptable arrival the same evening, and a traveller who would rather pay a modest fare difference than risk an overnight misconnect.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Flight number and arrival time.
- Passengers and luggage.
- Destination address.
- Child-seat or accessibility needs.

The instruction names the outcome ("You want ground transport arranged around a flight."), the ceiling (£250 where money applies), the decision point (today) and the deadline (Monday).

Instinct works the reversible steps first — in this skill that includes: require driver contact method, meeting point, and total price including waiting time. It reports options and evidence before any committing step, not after.

Approval moment: Prepaying an unverified provider is the risk; prefer pay-on-arrival or a cancellable booking until trust is earned. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Transfer confirmation with meeting point and delay policy, or an honest statement that this is outside coverage. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Duplicate or orphaned booking.** A replacement is bought while the original (or the carrier's free rebooking) is still valid, leaving two tickets and one refund fight. Recovery: confirm in the carrier's system which single reference is live, cancel the duplicate inside its free window if one exists, and keep both references in your own records.
- **Timezone or date-line slip.** Departure/arrival times are read in the wrong zone and the plan breaks by hours. Recovery: restate every leg in local time at each airport with the date spelled out, and re-check connections against minimum connect times before approving.
- **Stale fare or seat quoted as live.** Availability moved between the search and your approval, so the option you approved no longer exists at that price. Recovery: require a time-stamped re-quote with total price and fare rules before any payment, and treat every earlier number as expired.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: transfer confirmation with meeting point and delay policy, or an honest statement that this is outside coverage.
- [ ] Approval gate respected: prepaying an unverified provider is the risk; prefer pay-on-arrival or a cancellable booking until trust is earned. Confirm the approval you gave matches what was actually executed.
- [ ] A live booking reference exists in the carrier/hotel system and matches the approved dates, names and total.
- [ ] Every leg shows local times with dates, and connection margins are explicit.
- [ ] Cancellation/refund terms for what was bought are recorded next to the reference.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- If the carrier or hotel owes a free change (delay, cancellation, overbooking), that route is exhausted before any new money is spent.
- No ticket, room or transfer is paid for until the total price, fare/room rules and cancellation terms are shown and approved; a screenshot of a search result is not a booking.
- Passport, visa and payment-document numbers are never pasted into chat; document readiness is checked by expiry dates and names, not by sharing the documents.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: exact current official wording on model-training use/opt-out was NOT VERIFIED in the pages checked.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
