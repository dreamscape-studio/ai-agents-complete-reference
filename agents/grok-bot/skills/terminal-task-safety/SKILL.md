---
name: terminal-task-safety
description: Let a Bot use the shell on the cloud computer without endangering shared files.
---

# Terminal task safety

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Let a Bot use the shell on the cloud computer without endangering shared files. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Commands needed; folders in scope; backup state

## Procedure

1. Confine work to the bot's own folder
2. Forbid destructive or recursive commands without approval
3. Require the bot to show the command before running anything irreversible
4. Keep exports of important outputs outside the cloud computer

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Command log with outputs and no out-of-scope changes. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

The terminal can delete the shared folder faster than any Bot can rebuild it.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
