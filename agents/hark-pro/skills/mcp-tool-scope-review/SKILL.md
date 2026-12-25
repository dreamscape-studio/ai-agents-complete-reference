---
name: hark-pro-mcp-tool-scope-review
description: Review MCP tools connected to Hark so each tool's reach matches the job it was added for.
---

# Mcp Tool Scope Review (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Review MCP tools connected to Hark so each tool's reach matches the job it was added for.

## Hark surface
MCP tools (documented). Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Inventory each MCP tool, its data access and its write actions
2. Remove tools unused for a month; re-adding is cheap
3. Test each tool with a harmless call and check the result at the source

## Approval gate
Granting a tool write access or a broader scope. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Tool inventory with scope, last use and keep/remove decision. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
A forgotten tool retaining write access long after its project ended. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
