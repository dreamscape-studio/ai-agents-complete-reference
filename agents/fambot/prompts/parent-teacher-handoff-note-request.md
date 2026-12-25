# Parent-Teacher Meeting Prep Prompt: Handoff Note Request

[Fambot overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for handoff note request work centred on parent-teacher meeting prep. Documented basis: meeting dates and sign-ups arrive by school email. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Fambot: handoff note request for parent-teacher meeting prep.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Fambot. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Sign-up slot deadlines
- Questions per teacher
- Child work samples to review
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: Sign-up slots gone because the email sat buried.

## Weaker version to avoid
"Just handle parent-teacher meeting prep for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Booking and attending meetings stays with parents. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Meeting notes with agreed actions and dates. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Sign-up slots gone because the email sat buried.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
