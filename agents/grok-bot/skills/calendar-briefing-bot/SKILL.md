---
name: calendar-briefing-bot
description: Turn Outlook Calendar or another connected calendar into a morning brief.
---

# Calendar briefing Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Turn Outlook Calendar or another connected calendar into a morning brief. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Calendars; timezone; prep preferences

## Procedure

1. State the timezone explicitly
2. Ask for conflicts, travel gaps, and meetings lacking an agenda
3. Have it draft prep notes from linked documents
4. Forbid it from accepting, declining, or moving meetings without approval

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Brief with conflicts and prep gaps flagged. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

A Bot that can move meetings can also move the wrong one.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
