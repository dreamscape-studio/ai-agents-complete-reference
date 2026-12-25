---
name: allow-always-review
description: Audit standing approvals before they quietly widen.
---

# Reviewing allow-always grants

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Audit standing approvals before they quietly widen. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

List of remembered approvals if visible; recent Bot actions

## Procedure

1. Review each standing grant against the action it was meant for
2. Revoke grants whose context changed
3. Convert anything involving money or external messages back to allow once
4. Note the review date in your register. exact grant-management screens are not verified here

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Dated list of kept and revoked standing grants. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

A grant given for a test task can persist into production work.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
