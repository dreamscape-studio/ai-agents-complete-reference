---
name: hark-pro-parallel-browser-price-sweep
description: Use Hark's documented multi-browser Handoff to compare the same item across merchants in one pass instead of serial tabs.
---

# Parallel Browser Price Sweep (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Use Hark's documented multi-browser Handoff to compare the same item across merchants in one pass instead of serial tabs.

## Hark surface
Handoff (up to six simultaneous browsers per Hark launch material). Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Freeze the exact specification first: model, size, condition, warranty, delivery postcode
2. Assign one merchant per browser and record delivered price, not headline price
3. Flag listings that differ in specification instead of silently averaging them

## Approval gate
Any purchase; also creating merchant accounts to unlock a price. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
A table of merchant, delivered total, delivery date, return terms and source link per row. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Comparing a marketplace third-party seller with a first-party listing as if return rights were equal. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
