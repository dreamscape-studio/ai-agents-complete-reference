---
name: hark-pro-refund-and-return-chasing
description: Delegate the tedious follow-up on refunds and returns, with merchant contact kept polite and evidenced.
---

# Refund And Return Chasing (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Delegate the tedious follow-up on refunds and returns, with merchant contact kept polite and evidenced.

## Hark surface
Handoff plus email. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Record order number, amount, promised refund date and merchant policy
2. Chase on a fixed cadence, escalating tone only with approval
3. Keep every merchant reply linked to the claim

## Approval gate
Accepting store credit instead of a refund, or closing a claim. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Claim log with dates, replies and money actually received. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Declaring victory on a promised refund that never arrives. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
