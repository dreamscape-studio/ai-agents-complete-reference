# MCP Servers Cost Sheet Template

[Comma overview](../README.md) | [Templates index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for cost sheet work centred on mcp servers. Documented basis: MCP servers connect external tools to the agent. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Template
| Field | Your entry |
|---|---|
| Purpose (cost sheet) |  |
| Owner |  |
| Date and timezone |  |
| Server source, maintainer and transport (local or remote) |  |
| Tools it exposes and which are read versus write |  |
| Credentials it needs and where they are stored |  |
| Ceiling |  |
| Approval gate |  |
| Evidence link or reference |  |
| Open questions / NOT VERIFIED |  |

## Field guidance
1. Vet the server code or publisher before connecting credentials
2. Enable read tools first; add write tools one at a time
3. Test revocation by disabling the server mid-task

## Mini-example
A completed row names a real deadline, a numeric ceiling and an evidence reference you can open. If any of those three is blank, the template is decoration, not control.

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

## Fill-in template

| Field | Your entry |
|---|---|
| Task | mcp servers cost sheet |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |
