---
name: approval-policy-design
description: Set when a Bot must stop for allow once, allow always, or deny.
---

# Approval policy design

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Set when a Bot must stop for allow once, allow always, or deny. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Actions Bots take; money limits; message recipients

## Procedure

1. Sort actions into act-alone, ask-first, and never
2. Reserve allow always for narrow, reversible, low-value actions
3. Require allow once for sends, spends, and account changes
4. Write the policy where every bot can be reminded of it

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Approval matrix reviewed after the first week of prompts. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Allow always granted broadly turns a single approval into a standing permission.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
