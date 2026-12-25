---
name: hark-pro-subscription-renewal-watch
description: Have Hark watch renewal dates and price changes for subscriptions it can see, and report before charges land.
---

# Subscription Renewal Watch (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Have Hark watch renewal dates and price changes for subscriptions it can see, and report before charges land.

## Hark surface
Projects / proactive suggestions. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. List subscriptions, renewal dates, current price and cancel-by dates
2. Ask for a report a fixed number of days before each renewal
3. Price rises above a threshold trigger a decision prompt, not silent acceptance

## Approval gate
Cancelling or renewing anything. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Renewal calendar with prices and decision deadlines. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Assuming the agent sees subscriptions billed outside connected accounts; coverage is NOT VERIFIED. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
