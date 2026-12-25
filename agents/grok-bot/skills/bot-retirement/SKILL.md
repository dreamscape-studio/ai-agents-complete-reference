---
name: bot-retirement
description: Shut down a Bot without orphaning routines, files, or approvals.
---

# Retiring a Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Shut down a Bot without orphaning routines, files, or approvals. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Bot scope; routines; files; standing approvals

## Procedure

1. List its routines and stop them first
2. Move final outputs to the shared folder or export them
3. Revoke its standing approvals
4. Announce retirement to anyone who tasked it

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Retirement record: routines stopped, files kept, grants revoked. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

A retired Bot's routine can keep running after everyone forgets it.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
