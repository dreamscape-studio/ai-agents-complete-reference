# Notion Integration Prompt: Boundary Restatement

[Comma overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for boundary restatement work centred on notion integration. Documented basis: knowledge bases can be captured into and read from tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Comma: boundary restatement for notion integration.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Comma. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Workspaces and pages in scope
- What may be written versus only read
- Naming and filing conventions
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: A knowledge base filled with unsourced agent summaries.

## Weaker version to avoid
"Just handle notion integration for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Publishing or sharing pages externally waits for your yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Decision log page with dated, sourced entries. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A knowledge base filled with unsourced agent summaries.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
