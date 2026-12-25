---
name: caddy-booking-with-a-spend-ceiling
description: Booking with a spend ceiling with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Booking with a spend ceiling

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Scenario

Restaurant or ticket booking by text. You text Caddy instead of copying details between apps.

## What good looks like

A reply containing options first, booking only after approval, with anything uncertain flagged rather than guessed.

## What to include

Date, party size, ceiling, plus who may be contacted and what must never happen without your yes.

## What can go wrong

Fees pushing the total past the ceiling unnoticed. The fix is boring and effective: read the confirmation, compare with the source, then approve.

## Next step

If this works twice on low-stakes items, widen the scope one tool or one alert rule at a time; disconnect anything unused.
