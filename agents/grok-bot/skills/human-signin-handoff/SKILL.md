---
name: human-signin-handoff
description: Plan for passkeys, CAPTCHAs, QR approvals, and bank verification a Bot cannot finish.
---

# Human sign-in handoff

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Plan for passkeys, CAPTCHAs, QR approvals, and bank verification a Bot cannot finish. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Accounts involved; steps likely to block; your availability

## Procedure

1. Identify blocking steps before starting
2. Schedule the task when you can step in
3. Never share one-time codes in chat
4. After sign-in, confirm what session now persists on the shared computer

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Completed sign-in with session noted in the register. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

A persisted session is reachable by every personal Bot.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
