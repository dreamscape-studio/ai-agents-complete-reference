# Gmail Integration Prompt: Status without Retry

[Comma overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for status without retry work centred on gmail integration. Documented basis: connected apps can include email with approval-gated sending. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Comma: status without retry for gmail integration.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Comma. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Which mailbox and which labels are in scope
- Draft-only versus send permission
- Senders that must never be auto-handled
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: A draft sent in your name with a tone or fact you never approved.

## Weaker version to avoid
"Just handle gmail integration for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Sending any email waits for your yes on the exact final text. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Triage record with drafts you approved, edited or rejected. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A draft sent in your name with a tone or fact you never approved.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
