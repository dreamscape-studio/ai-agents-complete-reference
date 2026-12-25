---
name: hark-pro-restaurant-reservation-brief
description: Reserve tables through Handoff with party size, timing and occasion details handled once.
---

# Restaurant Reservation Brief (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Reserve tables through Handoff with party size, timing and occasion details handled once.

## Hark surface
Handoff booking. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Give party size, cuisine likes/dislikes, area and latest acceptable seating
2. Note occasion details worth passing to the restaurant
3. Confirm whether a card hold or deposit applies

## Approval gate
Any deposit or prepaid tasting menu. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Reservation confirmation with time, party size and deposit terms. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Reserving for the wrong date because 'this Friday' was ambiguous. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
