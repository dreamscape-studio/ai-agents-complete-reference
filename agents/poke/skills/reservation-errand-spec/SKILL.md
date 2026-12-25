---
name: reservation-errand-spec
description: "Reservation Errand Spec skill."
---

# Poke — Reservation Errand Spec

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Specify a reservation errand: party, window, flexibility, and what not to accept.

## When to use it

Use this skill when: specify a reservation errand: party, window, flexibility, and what not to accept.

## Inputs to give Poke

Venue type, date window, party size, deal-breakers

## Method

1. Give a window, not a single slot, if flexible.
2. Name deal-breakers: noise, seating, deposit.
3. Cap any deposit explicitly.
4. Ask for confirmation name and number.

## Guardrail

A reservation under the wrong name or time is a failed errand, however friendly.

## Done when

Bookings you can actually use.

## Copy-ready starter

```text
Help me with: reservation errand spec. Inputs: Venue type, date window, party size, deal-breakers. Ask me before spending, sending, or booking anything. Report back with: bookings you can actually use.
```

## Worked example

Illustrative scenario (invented details): a family visit booked around a fixed event, with one traveller arriving a day after the others. The job: Specify a reservation errand: party, window, flexibility, and what not to accept.

- **Input — Venue type:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Date window:** the next 14 days only, then review.
- **Input — Party size:** as written in the brief, with anything missing flagged rather than assumed (for party size specifically, re-checked at run time).
- **Input — Deal-breakers:** the current, dated version from Kite Logistics, not last month's copy.

Run: Poke works the method in order — give a window, not a single slot, if flexible; then name deal-breakers: noise, seating, deposit; then cap any deposit explicitly. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): bookings you can actually use. In this scenario that arrives as a one-page trip sheet: legs, confirmations, and what changed since booking, dated and checkable against the source in under a minute.

Boundary in play: a reservation under the wrong name or time is a failed errand, however friendly. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Documents or entry requirements are assumed ready because they were fine last trip. **Recovery:** check expiry dates and requirements against this trip's dates and destination, and surface anything expiring within six months; for reservation errand spec, re-check venue type against the source before re-running.
- **Failure:** Times are handled in the wrong timezone, so a reminder or pickup fires hours early or late. **Recovery:** restate every time with its timezone named, and convert the two most critical ones by hand to check; in reservation errand spec specifically, compare the result with the evidence expected (bookings you can actually use) and treat any mismatch as this failure.
- **Failure:** A plan assumes a connection, check-in window or transfer that the actual booking does not allow. **Recovery:** rebuild the timeline from the confirmation documents, not from the summary, and flag any gap under the safe minimum; in reservation errand spec specifically, compare the result with the evidence expected (bookings you can actually use) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: bookings you can actually use.
- [ ] Inputs actually used were the ones named (Venue type; date window; party size) — nothing extra was pulled in.
- [ ] Check that every anchored item (ride, hotel, meeting) still fits the final arrival/departure times (for reservation errand spec, against venue type).
- [ ] Open each confirmation yourself and match date, time, timezone and name spelling against the plan (for reservation errand spec, against venue type).
- [ ] Boundary held: a reservation under the wrong name or time is a failed errand, however friendly.
- [ ] Uncertain, skipped or guessed items in reservation errand spec are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow — in reservation errand spec this protects bookings you can actually use.
- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you.
- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown.
- Skill-specific boundary for reservation errand spec: a reservation under the wrong name or time is a failed errand, however friendly.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
