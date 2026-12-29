---
name: doti-trip-planning-research
description: "Trip Planning Research with Doti, the texting AI assistant. Use when: You want an itinerary built from live web research."
---

# Trip Planning Research (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You want an itinerary built from live web research.

## Steps
1. Give dates, party size, budget ceiling, pace, and interests to weight.
2. Ask for lodging areas and venue picks with links, not bookings.
3. Require travel-time realism between stops and one rest block per day.
4. Approve the plan before Doti books, reserves, or messages anyone.

## Guardrail
Opening hours and availability change. Confirm anything time-critical directly.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Handle this: you want an itinerary built from live web research. Dates are the evening before 06 September, party of 3; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For you want an itinerary built from live web research, Doti works the skill in order: (1) Give dates, party size, budget ceiling, pace, and interests to weight; (2) Ask for lodging areas and venue picks with links, not bookings; (3) Require travel-time realism between stops and one rest block per day; (4) Approve the plan before Doti books, reserves, or messages anyone. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (you want an itinerary built from live web research), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Opening hours and availability change. Confirm anything time-critical directly — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A delay, gate, or schedule change alert arrives after the decision point it was meant to inform.** Recovery: Set the alert threshold and cadence around your decision points, and verify critical changes directly with the airline or venue.
- **Options are ranked on criteria you never stated, so the 'best' pick optimises the wrong thing.** Recovery: State criteria and weights up front and have the ranking show its scoring against them.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in trip planning research (doti), that means 'you want an itinerary built from live web research' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Evidence for trip planning research (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give dates, party size, budget ceiling, pace, and interests to weight.
- [ ] The approval gate held: nothing in trip planning research (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.
- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Keep your own copies of confirmations outside the agent, so a shutdown or lockout cannot strand a trip.
- Doti-specific, applied to trip planning research (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sponsored or affiliate content is labelled as such and never counted as independent evidence.

## Capability grounding

For trip planning research (doti) (you want an itinerary built from live web research), this skill rests on documented Doti capability: trip and weekend planning with venue and lodging suggestions (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
