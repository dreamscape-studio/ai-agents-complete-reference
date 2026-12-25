---
name: ride-errand-coordination
description: "Ride Errand Coordination skill."
---

# Poke — Ride Errand Coordination

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Coordinate a ride errand with pickup precision and a fallback if the ride fails.

## When to use it

Use this skill when: coordinate a ride errand with pickup precision and a fallback if the ride fails.

## Inputs to give Poke

Pickup point, time, destination, passengers, luggage

## Method

1. Give exact pickup landmark.
2. Add buffer before any deadline.
3. Name the fallback: rebook, taxi, or call you.
4. Share only necessary passenger details.

## Guardrail

Ride availability and coverage areas are NOT VERIFIED here.

## Done when

Rides that show up where you are.

## Copy-ready starter

```text
Help me with: ride errand coordination. Inputs: Pickup point, time, destination, passengers, luggage. Ask me before spending, sending, or booking anything. Report back with: rides that show up where you are.
```

## Worked example

Illustrative scenario (invented details): a family visit booked around a fixed event, with one traveller arriving a day after the others. The job: Coordinate a ride errand with pickup precision and a fallback if the ride fails.

- **Input — Pickup point:** the narrow version covering Jonas Weber's items only, widened later if it works.
- **Input — Time:** the current, dated version from Helios Labs, not last month's copy.
- **Input — Destination:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Passengers:** the current, dated version from Alder & Co., not last month's copy.

Run: Poke works the method in order — give exact pickup landmark; then add buffer before any deadline; then name the fallback: rebook, taxi, or call you. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): rides that show up where you are. In this scenario that arrives as a dated timeline with every time's timezone named and anchors re-confirmed, dated and checkable against the source in under a minute.

Boundary in play: ride availability and coverage areas are NOT VERIFIED here. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Name the fallback: rebook, taxi, or call you" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of ride errand coordination.
- **Failure:** Documents or entry requirements are assumed ready because they were fine last trip. **Recovery:** check expiry dates and requirements against this trip's dates and destination, and surface anything expiring within six months; for ride errand coordination, re-check pickup point against the source before re-running.
- **Failure:** A plan assumes a connection, check-in window or transfer that the actual booking does not allow. **Recovery:** rebuild the timeline from the confirmation documents, not from the summary, and flag any gap under the safe minimum; in ride errand coordination specifically, compare the result with the evidence expected (rides that show up where you are) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: rides that show up where you are.
- [ ] Inputs actually used were the ones named (Pickup point; time; destination) — nothing extra was pulled in.
- [ ] Open each confirmation yourself and match date, time, timezone and name spelling against the plan (for ride errand coordination, against pickup point).
- [ ] Check that every anchored item (ride, hotel, meeting) still fits the final arrival/departure times (for ride errand coordination, against pickup point).
- [ ] Boundary held: ride availability and coverage areas are NOT VERIFIED here.
- [ ] Uncertain, skipped or guessed items in ride errand coordination are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown — in ride errand coordination this protects rides that show up where you are.
- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Skill-specific boundary for ride errand coordination: ride availability and coverage areas are NOT VERIFIED here.

## Capability grounding and NOT VERIFIED

Documented basis: Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
