---
name: folk-restaurant-booking-maintenance-routine
description: "Restaurant Booking: Maintenance Routine for Folk, grounded in documented capabilities checked 2026-12-25."
---

# Restaurant Booking: Maintenance Routine

[Folk overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for maintenance routine work centred on restaurant booking. Documented basis: restaurant booking was reported earlier in 2026; today NOT VERIFIED. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Party size, cuisine and budget
- Cancellation terms
- Confirmation evidence
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Test with a cancellable reservation
2. Verify confirmation with the restaurant
3. Keep booking authority explicit

## Guardrails specific to this skill
- Design against: A table booked for the wrong night or party size.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Booking waits for your confirmation of date, time and party. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Confirmation verified with the venue. Check it against the source system, not against Folk's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A table booked for the wrong night or party size.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.


## Worked example

**Input.** You message Folk: "Handle this: maintenance routine work centred on restaurant booking. Dates are the evening before 11 September, party of 4; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For maintenance routine work centred on restaurant booking, Folk works the skill in order: (1) Test with a cancellable reservation; (2) Verify confirmation with the restaurant; (3) Keep booking authority explicit. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (maintenance routine work centred on restaurant booking), plus a plain statement of anything still open. That matches this skill's evidence bar: Confirmation verified with the venue. Check it against the source system, not against Folk's own summary of itself.

## Failure modes and recovery

- **A table booked for the wrong night or party size — the named risk for restaurant booking: maintenance routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The cheapest option hides a non-refundable fare, a long layover, or a baggage fee that changes the real comparison.** Recovery: Compare on total cost plus terms (refund, bags, layover), and require those three fields in every option shown.
- **An errand batch assumes a shop, service, or person is available and the whole batch collapses on the day.** Recovery: Confirm opening hours/availability from the source before the run, and name a fallback for the critical item.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in restaurant booking: maintenance routine, that means 'maintenance routine work centred on restaurant booking' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Check the cancellation/change deadline is recorded where you will see it before it passes.
- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Evidence for restaurant booking: maintenance routine is present and checked at the source: Confirmation verified with the venue.
- [ ] Inputs for restaurant booking: maintenance routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in restaurant booking: maintenance routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.
- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Keep your own copies of confirmations outside the agent, so a shutdown or lockout cannot strand a trip.
- Folk-specific, applied to restaurant booking: maintenance routine: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Location and routine patterns (when the home is empty) are sensitive; share them only with named people who need them.

## Capability grounding

For restaurant booking: maintenance routine (maintenance routine work centred on restaurant booking), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'maintenance routine work centred on restaurant booking' with a low-stakes run before relying on it.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
