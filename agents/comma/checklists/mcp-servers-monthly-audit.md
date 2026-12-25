# MCP Servers Checklist: Monthly Audit

[Comma overview](../README.md) | [Checklists index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for monthly audit work centred on mcp servers. Documented basis: MCP servers connect external tools to the agent. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Server source, maintainer and transport (local or remote)
- Tools it exposes and which are read versus write
- Credentials it needs and where they are stored
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Checklist: monthly audit
- [ ] Vet the server code or publisher before connecting credentials
- [ ] Enable read tools first; add write tools one at a time
- [ ] Test revocation by disabling the server mid-task
- [ ] Ceiling and deadline restated in the current thread or task.
- [ ] Gate confirmed: consequential steps wait for your explicit yes.
- [ ] Evidence location named before work starts.

## If an item fails
Stop at that item. A checklist you override silently is worse than none, because it manufactures confidence.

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
