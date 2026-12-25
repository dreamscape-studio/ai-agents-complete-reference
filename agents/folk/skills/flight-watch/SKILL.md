---
name: flight-watch
description: "Flight Watch skill."
---

# Flight watch skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Track a booked or wanted flight for delays, gate changes, cancellation, or fare drops.

## Folk-specific setup

Provide route, dates, airline/flight if booked, delay threshold in minutes, and stop date; ask for silence when nothing changes.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Verify critical changes with the airline; messaging alerts can lag.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Handle this: track a booked or wanted flight for delays, gate changes, cancellation, or fare drops. Dates are Thursday 03 June at 15:30, party of 4; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For track a booked or wanted flight for delays, gate changes, cancellation, or fare drops, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (track a booked or wanted flight for delays, gate changes, cancellation, or fare drops), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Verify critical changes with the airline; messaging alerts can lag — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Times are quoted in the wrong timezone, so a departure, check-in, or cancellation deadline is misread by hours.** Recovery: Restate every time with its timezone and city, and cross-check against the airline/venue source before relying on it.
- **A confident summary rests on a stale page, a sponsored listing, or a review of a different model/variant.** Recovery: Require source links with dates, separate sponsored from organic results, and re-check the decisive spec on the maker's page.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in flight watch, that means 'track a booked or wanted flight for delays, gate changes, cancellation, or fare drops' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Check the cancellation/change deadline is recorded where you will see it before it passes.
- [ ] Evidence for flight watch is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for flight watch were confirmed before starting, in particular: Provide route, dates, airline/flight if booked, delay threshold in minutes, and stop date; ask for silence when nothing changes.
- [ ] The approval gate held: nothing in flight watch was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.
- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Keep your own copies of confirmations outside the agent, so a shutdown or lockout cannot strand a trip.
- Folk-specific, applied to flight watch: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.

## Capability grounding

For flight watch (track a booked or wanted flight for delays, gate changes, cancellation, or fare drops), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'track a booked or wanted flight for delays, gate changes, cancellation, or fare drops' with a low-stakes run before relying on it.
