---
name: bot-roster-design
description: Decide how many named Bots you actually need before creating any.
---

# Bot roster design

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Decide how many named Bots you actually need before creating any. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

List of recurring jobs; owners; sensitive accounts each job touches

## Procedure

1. Group jobs by outcome, not by app
2. Merge jobs that share the same files and sign-ins
3. Split only where tone, audience, or schedule truly differs
4. Write one sentence of scope and one of exclusion per bot

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

A roster table with Bot name, job, exclusions, and owner. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Many Bots do not create isolation: all personal Bots share one cloud computer, files, and sign-ins.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
