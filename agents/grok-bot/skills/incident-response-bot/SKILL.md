---
name: incident-response-bot
description: Use a Bot to gather facts during an incident while humans decide.
---

# Incident response with a Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Use a Bot to gather facts during an incident while humans decide. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Incident scope; systems; communication rules

## Procedure

1. Task the bot with timelines and log gathering, not fixes
2. Forbid external messages without approval
3. Preserve evidence before cleanup
4. Write the incident note while facts are fresh

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Timeline with sources; decisions kept human. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

An eager Bot can destroy the evidence of what happened.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
