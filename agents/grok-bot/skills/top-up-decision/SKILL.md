---
name: top-up-decision
description: Decide whether a usage top-up beats waiting or upgrading.
---

# Top-up decisions

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Decide whether a usage top-up beats waiting or upgrading. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Pool state; urgent work; top-up cost if shown

## Procedure

1. Name the work the top-up unblocks and its value
2. Check whether rescheduling to the next pool reset suffices
3. Compare repeated top-ups with the next tier
4. Record the decision. top-up pricing mechanics are not verified here

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Top-up decision note with alternatives considered. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Reflex top-ups hide a budgeting problem.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
