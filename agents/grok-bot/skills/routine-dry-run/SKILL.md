---
name: routine-dry-run
description: Prove a new routine on copies before it touches real recipients or money.
---

# Routine dry runs

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Prove a new routine on copies before it touches real recipients or money. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Routine description; sample data; expected output

## Procedure

1. Run the routine in draft-only mode
2. Compare output field by field with your manual result
3. Inject one exception (missing file, changed price, no reply) and watch the fallback
4. Only then enable sending or spending, still behind approval

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Dry-run report with differences and exception behaviour. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

A routine that runs while devices are closed can repeat an error many times before you look.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
