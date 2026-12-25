---
name: fambot-read-only-posture-audit-routine
description: Read-Only Posture: Audit Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# Read-Only Posture: Audit Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for audit routine work centred on read-only posture. Documented basis: Fambot states it does not send email or edit calendars without permission. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Actions you wish it took versus must never take
- Permission prompts you have seen
- Manual steps you accept keeping
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. List every manual step the digest still requires
2. Grant permissions one at a time, if at all
3. Re-review permissions after any beta change

## Guardrails specific to this skill
- Design against: Permission creep during beta feature launches.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Each new permission is a fresh parent decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Permission register with grant dates and reasons. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Permission creep during beta feature launches.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
