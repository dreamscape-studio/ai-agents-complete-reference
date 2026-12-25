---
name: hark-pro-handoff-checkout-rehearsal
description: Rehearse a website checkout in Handoff and stop before payment so surprises surface while they are still free.
---

# Handoff Checkout Rehearsal (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Rehearse a website checkout in Handoff and stop before payment so surprises surface while they are still free.

## Hark surface
Handoff cloud browser. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Open the exact merchant page, build the cart, apply only codes the user supplied, and read the final total including shipping, tax and fees aloud in the summary
2. Note every upsell, subscription toggle and pre-ticked box encountered, with its default state
3. Stop on the payment screen; never enter vault credentials during a rehearsal

## Approval gate
Payment itself, and any account creation the site demands mid-checkout. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Screenshot or quoted line items, grand total, delivery estimate, and the list of defaults found. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Treating the rehearsal total as final when the merchant recalculates tax at payment; say which figures are provisional. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
