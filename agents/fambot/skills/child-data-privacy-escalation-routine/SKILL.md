---
name: fambot-child-data-privacy-escalation-routine
description: Child Data Privacy Review: Escalation Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# Child Data Privacy Review: Escalation Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for escalation routine work centred on child data privacy review. Documented basis: family email and calendar details go to AI providers in the USA, deleted within 30 days per Fambot. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Data types connected (school, routine, health mentions)
- Trust and safety page commitments: no sale, no training, OAuth, encryption
- Subprocessors named and their roles
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Read the trust page before connecting
2. Minimise connected mailboxes to school-relevant ones
3. Re-read after any policy update and note changes

## Guardrails specific to this skill
- Design against: Connecting every family mailbox because setup made it easy.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Expanding connected data about children is a deliberate parent decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Privacy review sheet with dates and open questions. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Connecting every family mailbox because setup made it easy.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
