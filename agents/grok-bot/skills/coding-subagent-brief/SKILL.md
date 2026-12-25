---
name: coding-subagent-brief
description: Delegate a coding task to a cloud coding agent or subagent with a testable brief.
---

# Briefing a coding subagent

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Delegate a coding task to a cloud coding agent or subagent with a testable brief. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Repository or files on the cloud computer; acceptance tests; forbidden changes

## Procedure

1. State the behaviour change, not just the file to edit
2. Name tests that must pass and areas not to touch
3. Require a diff summary and test output
4. Keep merge or deploy behind your approval

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Diff plus test evidence, unmerged until you approve. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

A passing summary is not a passing test run.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
