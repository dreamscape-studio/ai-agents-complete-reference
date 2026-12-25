---
name: travel-itinerary
description: "Travel Itinerary skill."
---

# Travel itinerary skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Day-by-day plan with bookings checklist and watchers.

## Folk-specific setup

Give dates, budget, interests, mobility needs; separate research from booking approvals; add flight watch.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Check visas, entry rules, and prices on official sources.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Handle this: day-by-day plan with bookings checklist and watchers. Dates are the evening before 16 June, party of 5; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For day-by-day plan with bookings checklist and watchers, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (day-by-day plan with bookings checklist and watchers), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Check visas, entry rules, and prices on official sources — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The cheapest option hides a non-refundable fare, a long layover, or a baggage fee that changes the real comparison.** Recovery: Compare on total cost plus terms (refund, bags, layover), and require those three fields in every option shown.
- **A delay, gate, or schedule change alert arrives after the decision point it was meant to inform.** Recovery: Set the alert threshold and cadence around your decision points, and verify critical changes directly with the airline or venue.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in travel itinerary, that means 'day-by-day plan with bookings checklist and watchers' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Check the cancellation/change deadline is recorded where you will see it before it passes.
- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Evidence for travel itinerary is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for travel itinerary were confirmed before starting, in particular: Give dates, budget, interests, mobility needs; separate research from booking approvals; add flight watch.
- [ ] The approval gate held: nothing in travel itinerary was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Share live location only for the journey window and only with named people.
- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.
- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Folk-specific, applied to travel itinerary: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.

## Capability grounding

For travel itinerary (day-by-day plan with bookings checklist and watchers), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'day-by-day plan with bookings checklist and watchers' with a low-stakes run before relying on it.
