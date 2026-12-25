---
name: fambot-sports-practice-verification-routine
description: Sports Practice Changes: Verification Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# Sports Practice Changes: Verification Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for verification routine work centred on sports practice changes. Documented basis: practice changes and equipment needs surface from activity mail. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Teams, coaches and sender addresses
- Kit per sport
- Carpool arrangements
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Map coach senders so changes are recognised
2. Check kit against the digest the night before
3. Confirm carpool changes between parents directly

## Guardrails specific to this skill
- Design against: Practice moved and the digest item sat unread.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Carpool changes are confirmed person to person. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Practice change log with acknowledgement. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Practice moved and the digest item sat unread.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
