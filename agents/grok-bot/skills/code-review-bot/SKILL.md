---
name: code-review-bot
description: Use a Bot as a first-pass reviewer whose findings you verify.
---

# Code review Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Use a Bot as a first-pass reviewer whose findings you verify. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Diff or pull request; project conventions; risk areas

## Procedure

1. Ask for findings ordered by severity with file and line references
2. Require it to separate bugs from style opinions
3. Verify each serious finding yourself
4. Track false positives so the brief improves

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Review list with verified and dismissed findings. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Review Bots miss context and invent issues with equal confidence.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
