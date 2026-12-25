---
name: travel-research-bot
description: Research trips with prices and terms, stopping before any booking.
---

# Travel research Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Research trips with prices and terms, stopping before any booking. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Dates; budget; travellers; must-haves

## Procedure

1. Require total price including fees and cancellation terms per option
2. Ask for source links and the time prices were checked
3. Recommend one option with reasons
4. Book nothing without allow once on the exact itinerary

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Option table with totals, terms, and check time. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Prices move; a researched fare is not a held fare.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
