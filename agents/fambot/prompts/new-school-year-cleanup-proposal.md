# New School Year Onboarding Prompt: Cleanup Proposal

[Fambot overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for cleanup proposal work centred on new school year onboarding. Documented basis: a new year brings new senders, teachers and routines. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Fambot: cleanup proposal for new school year onboarding.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Fambot. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- New teacher and school sender addresses
- Forms due in the first fortnight
- Updated emergency contacts
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: Last year sender rules hiding this year mail.

## Weaker version to avoid
"Just handle new school year onboarding for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Connecting new accounts or schools is a parent decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Updated sender map and accuracy tally. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Last year sender rules hiding this year mail.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
