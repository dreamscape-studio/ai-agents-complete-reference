---
name: fambot-school-closures-onboarding-routine
description: School Closure and Delay Alerts: Onboarding Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# School Closure and Delay Alerts: Onboarding Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for onboarding routine work centred on school closure and delay alerts. Documented basis: closures and delays are the highest-stakes digest items. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Official closure channels per school
- Childcare fallback for closure days
- Work notification duties
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Treat digest closure alerts as a prompt to check the official channel
2. Pre-agree childcare fallback before winter
3. Log every closure alert accuracy

## Guardrails specific to this skill
- Design against: A false closure alert causing a missed school day, or the reverse.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Keeping a child home is decided from official sources, not the digest alone. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Closure log matched to official announcements. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A false closure alert causing a missed school day, or the reverse.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
