---
name: connector-onboarding
description: Connect Gmail, Notion, Slack, Outlook, or Teams one at a time, least sensitive first.
---

# Connector onboarding

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Connect Gmail, Notion, Slack, Outlook, or Teams one at a time, least sensitive first. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Account to connect; task it enables; scope options offered

## Procedure

1. Start with the least sensitive account
2. Use the official sign-in flow, never paste a password or one-time code into chat
3. Choose the narrowest scope offered
4. Run one harmless task and verify against the source app
5. Record the connection and revocation path

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Connection register entry plus verified harmless task. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Every connector widens what any Bot on the shared computer may reach.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
