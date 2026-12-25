# Background Cloud Work Prompt: Decision Brief

[Doti overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for decision brief work centred on background cloud work. Documented basis: Doti works in a private cloud workspace and texts back when done. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Doti: decision brief for background cloud work.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Doti. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Tasks suitable for unattended background work
- Expected duration and check-in cadence
- How you will verify results independently
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: Re-asking mid-task and duplicating an external action on retry.

## Weaker version to avoid
"Just handle background cloud work for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Background work prepares; sending, booking and buying wait for your confirmation text. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Completion text with links or confirmations you opened yourself. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Re-asking mid-task and duplicating an external action on retry.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
