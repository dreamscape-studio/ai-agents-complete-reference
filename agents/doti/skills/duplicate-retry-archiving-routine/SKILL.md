---
name: doti-duplicate-retry-archiving-routine
description: Duplicate Action Prevention: Archiving Routine for Doti, grounded in documented capabilities checked 2026-12-25.
---

# Duplicate Action Prevention: Archiving Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for archiving routine work centred on duplicate action prevention. Documented basis: retries can duplicate an external action; verify status before re-asking. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Actions where duplication is costly
- Status-check wording that never re-executes
- Confirmation evidence per action type
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Ask status only when a reply is slow
2. Check the merchant, calendar or sent folder before any retry
3. Log near-duplicates to tune your patience threshold

## Guardrails specific to this skill
- Design against: Two bookings, two sent emails or two payments from one intent.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Re-issuing a consequential instruction waits until status is proven. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Status-check log showing no duplicate external actions. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Two bookings, two sent emails or two payments from one intent.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
