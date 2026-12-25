# Permission Slip Deadlines Prompt: Decision Brief

[Fambot overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for decision brief work centred on permission slip deadlines. Documented basis: school email extraction surfaces permission slips and sign-up deadlines. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Fambot: decision brief for permission slip deadlines.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Fambot. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Slip types your schools send (paper, portal, email)
- Signing authority per child
- Deadline buffer you want before the real cutoff
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: A slip buried in a newsletter surfacing the night before the trip.

## Weaker version to avoid
"Just handle permission slip deadlines for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Signing and returning slips stays with a parent; the digest only surfaces. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Slip tracker with surfaced, signed and returned dates. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A slip buried in a newsletter surfacing the night before the trip.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
