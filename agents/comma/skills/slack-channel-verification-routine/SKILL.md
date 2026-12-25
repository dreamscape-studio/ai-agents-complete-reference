---
name: comma-slack-channel-verification-routine
description: Slack Channel Operations: Verification Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Slack Channel Operations: Verification Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for verification routine work centred on slack channel operations. Documented basis: messaging channels can capture and approve work. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Channels where the agent may read or post
- Approval format that counts as your yes
- Quiet hours per channel
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Start in a private channel with only you
2. Require totals and recipients echoed before any approval counts
3. Review a week of channel actions against the task board

## Guardrails specific to this skill
- Design against: Approvals given casually in chat being treated as blanket consent.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Posting in shared channels in your name waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Channel log reconciled with task states. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approvals given casually in chat being treated as blanket consent.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
