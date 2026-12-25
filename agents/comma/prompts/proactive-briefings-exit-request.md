# Proactive Briefings Prompt: Exit Request

[Comma overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for exit request work centred on proactive briefings. Documented basis: routines deliver scheduled briefings without being asked each time. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Comma: exit request for proactive briefings.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Comma. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Briefing contents ranked by decision value, not volume
- Delivery time, timezone and channel
- What must never appear in a briefing (secrets, other people data)
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: Briefings padded with stale items that bury the one decision that matters.

## Weaker version to avoid
"Just handle proactive briefings for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Briefings inform; any action they recommend becomes a separate gated task. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Three consecutive briefings where every line was actionable or explicitly empty. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Briefings padded with stale items that bury the one decision that matters.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
