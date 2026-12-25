---
name: logistics-route-planning-delivery
description: Plan multi-drop delivery routes balancing time windows, vehicle capacity, and driver hours.
license: MIT
---

# Delivery Route Planning

Category: professions / logistics

## When to use
A day's deliveries must be sequenced for drivers.

## Inputs
- Orders with addresses and windows
- vehicle capacities
- driver shifts

## Steps
1. Geocode and sanity-check addresses before routing; bad postcodes ruin routes
2. Cluster drops geographically and sequence around fixed time windows first
3. Check total weight and cube against vehicle limits, not just drop count
4. Build in loading order so first drops are last on the vehicle
5. Allow realistic service time per stop and legal break placement for the driver
6. Give drivers a route sheet with contact numbers, access notes, and failed-delivery instructions

## Outputs
Route sheets, load order, and driver instructions.

## Limits and pitfalls
Driver hours, tachograph, and road-safety law are hard limits; a route that needs speeding is a failed route.
