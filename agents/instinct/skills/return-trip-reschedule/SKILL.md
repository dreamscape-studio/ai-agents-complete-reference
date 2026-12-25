---
name: return-trip-reschedule
description: "Instinct skill: Return-trip reschedule. The trip home needs to move earlier or later."
---

# Instinct skill: Return-trip reschedule

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

The trip home needs to move earlier or later.

## Inputs to gather first

- Booking reference
- New date window
- Reason category (which affects fees)
- Knock-on bookings

## Workflow

1. Check the fare rules before requesting the change
2. Compare change fee plus fare difference against a new ticket
3. Confirm baggage and seat survive the change
4. Update anyone meeting you

## Approval gate

Approve the combined fee-plus-difference figure, not the fee alone.

## Evidence of done

Changed return with new reference and the full cost of the change stated

## Instinct-specific notes

Trip planning, flight finding, and reacting to flight delays are documented Instinct capabilities. Fares, seats, and rebooking options change minute by minute, so treat every quoted option as time-stamped and require the total price, fare rules, and a confirmation reference before you rely on it. Specific airline, hotel, or transfer coverage is NOT VERIFIED.
## Worked example

Concrete case: a two-leg trip with one tight connection, a latest acceptable arrival the same evening, and a traveller who would rather pay a modest fare difference than risk an overnight misconnect.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Booking reference.
- New date window.
- Reason category (which affects fees).
- Knock-on bookings.

The instruction names the outcome ("The trip home needs to move earlier or later."), the ceiling ($60 where money applies), the decision point (within the hour) and the deadline (Saturday).

Instinct works the reversible steps first — in this skill that includes: confirm baggage and seat survive the change. It reports options and evidence before any committing step, not after.

Approval moment: Approve the combined fee-plus-difference figure, not the fee alone. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Changed return with new reference and the full cost of the change stated. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Duplicate or orphaned booking.** A replacement is bought while the original (or the carrier's free rebooking) is still valid, leaving two tickets and one refund fight. Recovery: confirm in the carrier's system which single reference is live, cancel the duplicate inside its free window if one exists, and keep both references in your own records.
- **Timezone or date-line slip.** Departure/arrival times are read in the wrong zone and the plan breaks by hours. Recovery: restate every leg in local time at each airport with the date spelled out, and re-check connections against minimum connect times before approving.
- **Stale fare or seat quoted as live.** Availability moved between the search and your approval, so the option you approved no longer exists at that price. Recovery: require a time-stamped re-quote with total price and fare rules before any payment, and treat every earlier number as expired.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: changed return with new reference and the full cost of the change stated.
- [ ] Approval gate respected: approve the combined fee-plus-difference figure, not the fee alone. Confirm the approval you gave matches what was actually executed.
- [ ] Every leg shows local times with dates, and connection margins are explicit.
- [ ] Cancellation/refund terms for what was bought are recorded next to the reference.
- [ ] A live booking reference exists in the carrier/hotel system and matches the approved dates, names and total.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Passport, visa and payment-document numbers are never pasted into chat; document readiness is checked by expiry dates and names, not by sharing the documents.
- If the carrier or hotel owes a free change (delay, cancellation, overbooking), that route is exhausted before any new money is spent.
- No ticket, room or transfer is paid for until the total price, fare/room rules and cancellation terms are shown and approved; a screenshot of a search result is not a booking.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

This skill rests on documented Instinct capabilities in [capabilities](../../capabilities.md): "Reschedule appointments and reservations". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: exact current official wording on model-training use/opt-out was NOT VERIFIED in the pages checked.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
