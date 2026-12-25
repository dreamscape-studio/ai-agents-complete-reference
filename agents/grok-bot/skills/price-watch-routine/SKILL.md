---
name: price-watch-routine
description: Watch prices and alert at your threshold, without buying.
---

# Price watch routine

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Watch prices and alert at your threshold, without buying. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Products; target prices; sellers you trust

## Procedure

1. Set the threshold and the exact variant
2. Require total delivered price in alerts
3. State how often to check so the usage pool is not drained
4. Buying always needs fresh approval

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Alert with total price and check time. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Frequent checks burn the shared weekly pool for small savings.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
