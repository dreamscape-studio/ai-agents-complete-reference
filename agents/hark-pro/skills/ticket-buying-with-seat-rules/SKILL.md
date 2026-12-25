---
name: hark-pro-ticket-buying-with-seat-rules
description: Buy event tickets through Handoff only inside pre-set seat, price and resale rules.
---

# Ticket Buying With Seat Rules (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Buy event tickets through Handoff only inside pre-set seat, price and resale rules.

## Hark surface
Handoff ordering. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Define sections, max per-ticket price including fees, and whether resale is allowed
2. Require the seat map position in the approval request
3. Official primary seller first unless resale is explicitly approved

## Approval gate
Payment, and any resale purchase. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Order confirmation with section/row/seat and total fees. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Fees revealed at the last step pushing the total past the ceiling unnoticed. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
