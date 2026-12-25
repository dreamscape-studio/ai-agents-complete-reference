# Quiet Hours and Escalation Prompt: Escalation Request

[Comma overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for escalation request work centred on quiet hours and escalation. Documented basis: routines and Loops can respect quiet hours with escalation rules. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Comma: escalation request for quiet hours and escalation.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Comma. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Quiet window per channel
- What counts as urgent enough to break quiet
- Escalation order if you do not respond
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: Everything marked urgent until quiet hours mean nothing.

## Weaker version to avoid
"Just handle quiet hours and escalation for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Breaking quiet hours for spending or sending still needs your yes when you wake. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Breach log with justification for each interruption. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Everything marked urgent until quiet hours mean nothing.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
