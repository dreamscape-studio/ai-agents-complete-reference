---
name: hark-pro-hotel-booking-terms-check
description: Check hotel terms that matter — cancellation, resort fees, check-in — before Handoff confirms.
---

# Hotel Booking Terms Check (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Check hotel terms that matter — cancellation, resort fees, check-in — before Handoff confirms.

## Hark surface
Handoff booking. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. State guests, bed needs, arrival time and accessibility requirements
2. Surface total price including taxes and property fees
3. Record the free-cancellation deadline as a calendar reminder

## Approval gate
Confirming a prepaid or non-refundable rate. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Confirmation number, total, cancellation deadline, property contact. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
A low nightly rate hiding mandatory property fees. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
