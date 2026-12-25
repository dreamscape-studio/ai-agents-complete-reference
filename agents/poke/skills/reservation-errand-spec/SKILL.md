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

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
