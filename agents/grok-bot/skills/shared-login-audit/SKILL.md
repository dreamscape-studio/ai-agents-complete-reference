---
name: shared-login-audit
description: Inventory every sign-in living on the shared computer and who can reach it.
---

# Shared login audit

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Inventory every sign-in living on the shared computer and who can reach it. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Connected apps; browser sign-ins; password-manager entries

## Procedure

1. List each account, why it was connected, and which bots use it
2. Flag accounts no bot needs
3. Remove or sign out of stale sessions where the product allows
4. Record how to revoke each connection outside grok bot

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Login register with purpose, Bots using it, and revocation path. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Separate Bots are not a security boundary; one compromised instruction can reach shared sign-ins.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
