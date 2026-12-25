---
name: competitor-watch-routine
description: Watch named competitors and report only material changes.
---

# Competitor watch routine

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Watch named competitors and report only material changes. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Competitor list; pages to watch; what counts as material

## Procedure

1. Define material: pricing, product, hiring signals, not every blog post
2. Require the changed text or link as evidence
3. Report on a schedule plus immediate alerts for pricing
4. Review false alarms monthly

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Change report with before-and-after evidence. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Watching everything produces noise nobody reads.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
