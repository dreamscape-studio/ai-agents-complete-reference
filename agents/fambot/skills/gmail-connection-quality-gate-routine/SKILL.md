---
name: fambot-gmail-connection-quality-gate-routine
description: Gmail Connection Scope: Quality Gate Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# Gmail Connection Scope: Quality Gate Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for quality gate routine work centred on gmail connection scope. Documented basis: the FAQ names Gmail and Google Calendar today; wider scope is NOT VERIFIED. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which mailbox receives school mail
- OAuth scopes requested at connect time
- Mail that must stay out of family processing
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Review scopes on the consent screen before approving
2. Connect the school-mail inbox, not every mailbox you own
3. Test disconnect and reconnect once

## Guardrails specific to this skill
- Design against: Connecting a work mailbox full of unrelated sensitive mail.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Granting OAuth access is a parent decision with scopes read aloud. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Consent-screen scope record with date. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Connecting a work mailbox full of unrelated sensitive mail.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
