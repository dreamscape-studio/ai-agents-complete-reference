# Persistent Task Board Prompt: Weekly Recap

[Comma overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for weekly recap work centred on persistent task board. Documented basis: tasks persist with in-progress, needs-review and done states across devices. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Comma: weekly recap for persistent task board.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Comma. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- The one-sentence outcome and which state the task should sit in at each stage
- Deadline with timezone and the review surface you will approve from
- Ceiling in money or credits (documented as 1,000 = $1, no rollover)
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: A task closed on the agent summary while the external action never landed.

## Weaker version to avoid
"Just handle persistent task board for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
The needs-review pause is the gate: nothing consequential leaves that state without your explicit yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
The closed task showing its evidence link, confirmation or diff, checked at the source. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A task closed on the agent summary while the external action never landed.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
