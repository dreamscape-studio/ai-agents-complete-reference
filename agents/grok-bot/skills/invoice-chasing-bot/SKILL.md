---
name: invoice-chasing-bot
description: Chase overdue invoices politely, with every message approved.
---

# Invoice chasing Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Chase overdue invoices politely, with every message approved. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Invoice list; client contacts; tone and escalation steps

## Procedure

1. Draft the first chase for approval
2. Agree the cadence and the point where a human takes over
3. Log every sent message and reply
4. Stop immediately on payment or dispute

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Chase log with approved messages and replies. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

A chase sent after payment damages the relationship it was collecting from.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
