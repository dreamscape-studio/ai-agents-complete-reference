---
name: hark-pro-moving-house-project
description: Coordinate a house move as a Project: viewings, contracts, utilities, address changes.
---

# Moving House Project (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Coordinate a house move as a Project: viewings, contracts, utilities, address changes.

## Hark surface
Projects plus Handoff forms. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Sequence tasks by dependency: notice, contract, utilities, movers, address updates
2. Track deposits and refund conditions per provider
3. Handoff prepares forms; signatures and payments stay approved step by step

## Approval gate
Signing, paying deposits, or cancelling existing utilities. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Task board with owners, deadlines, confirmation references. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Cancelling the old utility before the new supply is confirmed. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
