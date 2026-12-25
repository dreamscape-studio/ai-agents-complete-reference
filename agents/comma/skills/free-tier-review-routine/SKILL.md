---
name: comma-free-tier-review-routine
description: Free Tier Evaluation: Review Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Free Tier Evaluation: Review Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for review routine work centred on free tier evaluation. Documented basis: free tier offers unlimited chat on the included free model, own key for advanced models. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Jobs the free model must handle
- Where quality drops below usable
- Own-key cost if you supplement
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Run your five most common tasks on the free model
2. Score outputs blind against your current method
3. Price the own-key supplement from real usage, not guesses

## Guardrails specific to this skill
- Design against: Judging the free tier on demo prompts instead of your real work.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Adding a paid key or plan waits for your yes after the evaluation. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Scored task set with a keep, supplement or upgrade decision. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Judging the free tier on demo prompts instead of your real work.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
