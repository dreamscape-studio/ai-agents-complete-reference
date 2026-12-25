---
name: fambot-accuracy-first-week-review-routine
description: First-Week Accuracy Audit: Review Routine for Fambot, grounded in documented capabilities checked 2026-12-25.
---

# First-Week Accuracy Audit: Review Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for review routine work centred on first-week accuracy audit. Documented basis: accuracy is said to improve over the first week; no benchmark is published. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Ground truth: your own inbox scan
- Miss and false-alarm definitions
- Correction replies you send
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Scan the inbox yourself each evening of week one
2. Log misses and false alarms with source emails
3. Send corrections by text reply and watch improvement

## Guardrails specific to this skill
- Design against: Trusting week-one digests for high-stakes deadlines.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
High-stakes items are verified in the source email until accuracy is proven. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Accuracy tally by day with error examples. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Trusting week-one digests for high-stakes deadlines.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
