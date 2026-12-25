---
name: gmail-triage-bot
description: Have a named Bot sort an inbox into decisions, drafts, and noise without sending.
---

# Gmail triage Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Have a named Bot sort an inbox into decisions, drafts, and noise without sending. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Inbox rules; VIP senders; reply tone examples

## Procedure

1. Define categories before connecting: needs decision, draft reply, fyi, ignore
2. Require drafts only, never send, for the first weeks
3. Ask for sender, deadline, and suggested action per decision item
4. Sample-check classifications against the real inbox

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Triage list with drafts held for approval. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Misclassified mail hidden by a confident summary is still missed mail.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
