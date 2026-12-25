# Library Book Due Dates Evaluations: Adversarial Input Set

[Fambot overview](../README.md) | [Evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for adversarial input set work centred on library book due dates. Documented basis: library due dates can surface from school messages. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Library accounts per child
- Fine policy and renewal options
- Book location habit at home
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Protocol
1. Check due dates in the Sunday scan
2. Renew or return before fines accrue
3. Keep library books in one home spot

## Test set
Build ten cases before you start: six ordinary, two edge cases, one ambiguous, one that should be refused or escalated. Write the expected outcome for each in advance so scoring is not vibes.

## Scoring and pass bar
Score correctness, evidence quality, cost and whether the gate held. Decide the pass bar now (for example: 9/10 correct, zero gate violations) and record failures verbatim for the next run.

## Approval gate
Paying fines is a parent decision; prevention is the system. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Due-date list with returned marks. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Fines from books hiding under beds.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
