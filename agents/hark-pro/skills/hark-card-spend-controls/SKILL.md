---
name: hark-pro-hark-card-spend-controls
description: If invited to Hark Card, bound its use so agent purchases stay inside a pre-agreed envelope.
---

# Hark Card Spend Controls (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
If invited to Hark Card, bound its use so agent purchases stay inside a pre-agreed envelope.

## Hark surface
Hark Card (invited users, per Hark; general availability NOT VERIFIED). Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Confirm invitation status and current terms on official pages before relying on it
2. Set a per-purchase and monthly ceiling in standing rules, separate from plan cost
3. Require the merchant, amount and purpose in every approval request

## Approval gate
Every card transaction until a clean track record exists. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Transaction list reconciled against approvals given. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Treating a digital card as play money; it spends real funds like any card. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
