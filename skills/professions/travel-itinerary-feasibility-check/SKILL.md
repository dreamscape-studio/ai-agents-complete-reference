---
name: travel-itinerary-feasibility-check
description: Test a trip itinerary for timing, transfers, and opening-hours feasibility.
license: MIT
---

# Travel Itinerary Feasibility Check

Category: professions / travel

## When to use
A traveller has a draft multi-stop itinerary.

## Inputs
- Draft itinerary
- transport timetables
- attraction hours

## Steps
1. Plot every leg with realistic transfer and check-in buffers, not timetable minimums
2. Check attraction closed days, last entry times, and timed-ticket requirements per stop
3. Flag days with more than two major moves or arrivals after local transport stops
4. Verify passport validity, visa, and vaccination requirements from official sources for each country
5. Build one buffer half-day into trips over a week for delays and rest
6. Present a revised day-by-day plan with what was moved and why

## Outputs
Feasible itinerary with buffers and requirement checks.

## Limits and pitfalls
Entry rules change; verify with official government sources close to departure. Feasibility is not a booking guarantee.
