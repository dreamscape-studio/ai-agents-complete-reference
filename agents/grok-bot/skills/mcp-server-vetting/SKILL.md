---
name: mcp-server-vetting
description: Judge a custom MCP server by URL or command before giving a Bot its tools.
---

# Custom MCP server vetting

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Judge a custom MCP server by URL or command before giving a Bot its tools. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Server source; tools it exposes; data it can read or write

## Procedure

1. Identify who publishes the server and what each tool does
2. Separate read tools from write or delete tools
3. Test with throwaway data first
4. Require approval for any tool that sends, spends, or deletes. the complete connector catalogue is not verified

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Vetting note: publisher, tools, data reach, approval rule. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

An MCP tool is code acting with your accounts; a friendly name proves nothing.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
