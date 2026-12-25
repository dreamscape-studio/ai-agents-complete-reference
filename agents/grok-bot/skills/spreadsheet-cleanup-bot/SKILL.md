---
name: spreadsheet-cleanup-bot
description: Clean tabular data with a reconciliation check, not vibes.
---

# Spreadsheet cleanup Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Clean tabular data with a reconciliation check, not vibes. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Source file; column rules; totals that must reconcile

## Procedure

1. Work on a copy, never the original
2. State deduplication and date-format rules
3. Require row counts and key totals before and after
4. Sample-check changed rows against the source

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Cleaned copy with reconciliation numbers. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Silent row loss looks exactly like a tidy spreadsheet.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
