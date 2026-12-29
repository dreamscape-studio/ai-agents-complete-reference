---
name: travel-itinerary-planner
description: "Use to plan a trip itinerary balancing sights, rest, and logistics."
license: MIT
---

# Travel Itinerary Planner

## When to use

Use to plan a trip itinerary balancing sights, rest, and logistics.

## Inputs

- Destination
- dates
- budget
- interests
- travel companions
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Anchor fixed bookings: transport, lodging, timed entries.
2. Cluster sights by neighbourhood to cut transit.
3. Alternate heavy and light days to avoid exhaustion.
4. Leave one unscheduled half-day for discoveries or delays.
5. Build a day-by-day sheet with addresses and booking codes.

## Output

A day-by-day itinerary with clusters and buffer time.

## Quality checks

- Sights clustered geographically.
- Buffer half-day included.
- Booking codes in one place.

## Limits

- Adapt the system to the person's real capacity, health, caring duties, and work constraints; a plan that only works on a perfect week is a failed plan.
- Do not invent deadlines, commitments, or other people's availability. Confirm anything that depends on someone else.
- Productivity methods do not treat medical, mental-health, or sleep disorders. If exhaustion or insomnia persists, suggest qualified professional help instead of more optimisation.
