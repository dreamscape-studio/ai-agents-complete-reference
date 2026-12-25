# MCP Servers Data Exports: Memory and Preferences Export

[Comma overview](../README.md) | [Data Exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for memory and preferences export work centred on mcp servers. Documented basis: MCP servers connect external tools to the agent. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Server source, maintainer and transport (local or remote)
- Tools it exposes and which are read versus write
- Credentials it needs and where they are stored
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## What to request
Ask for mcp servers data in a machine-readable format, plus a human-readable summary. If no export path is documented in the overview pages, that absence is itself the finding: mark it NOT VERIFIED and ask support in writing.

## Sequence
1. Vet the server code or publisher before connecting credentials
2. Enable read tools first; add write tools one at a time
3. Test revocation by disabling the server mid-task

## Completeness check
Count records, spot-check the oldest and newest items, and open the files without Comma. An export you cannot open is not an exit plan.

## Approval gate
Each write-capable MCP tool is enabled only after your explicit approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Tool list with read/write split and a revocation test result. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A write-capable tool enabled by default and used beyond the brief.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
