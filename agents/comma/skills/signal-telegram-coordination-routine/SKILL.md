---
name: comma-signal-telegram-coordination-routine
description: Signal and Telegram Channels: Coordination Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Signal and Telegram Channels: Coordination Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for coordination routine work centred on signal and telegram channels. Documented basis: Signal and Telegram are documented capture and approval surfaces. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which chats the agent may see
- What a valid approval message looks like
- Sensitive topics banned from these channels
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Capture tasks from one chat for a week
2. Require the task link or ID in every approval
3. Test that a forwarded message cannot trigger action

## Guardrails specific to this skill
- Design against: Third-party messages treated as your instructions.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Actions triggered from messaging still pause at needs-review for consequential steps. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Capture log with task IDs created from messages. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Third-party messages treated as your instructions.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
