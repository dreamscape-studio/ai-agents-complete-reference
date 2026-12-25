---
name: background-task-handoff
description: Leave a Bot working while your devices are closed, safely.
---

# Background task handoff

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Leave a Bot working while your devices are closed, safely. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Task; deadline; what may proceed without you

## Procedure

1. Split the task into parts that may run unattended and parts that must wait
2. Set a report time and a stop condition
3. State the fallback if a sign-in or approval blocks progress
4. Check the evidence first when you return, before the summary

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Timestamped result with blockers named. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Unattended does not mean unsupervised; blocked Bots can also retry expensively.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
