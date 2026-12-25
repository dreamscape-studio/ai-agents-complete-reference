# Signal and Telegram Channels Cost Models: Usage Spike Scenario

[Comma overview](../README.md) | [Cost Models index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for usage spike scenario work centred on signal and telegram channels. Documented basis: Signal and Telegram are documented capture and approval surfaces. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which chats the agent may see
- What a valid approval message looks like
- Sensitive topics banned from these channels
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Documented price basis
Free $0; Personal $9.90/month excluding tax; Team Workspace $80/seat/month with 80,000 shared credits; credits display as 1,000 = $1 with no rollover; self-hosting shifts infrastructure and model costs to you. Prices are a dated snapshot (2026-12-25); confirm at checkout.

## Model
Total monthly cost = plan price + usage charges + purchases made for you + your review time valued honestly. Fill three scenarios (light, expected, spike) using your own last month of real tasks, not marketing examples.

## Build sequence
1. Capture tasks from one chat for a week
2. Require the task link or ID in every approval
3. Test that a forwarded message cannot trigger action

## Ceiling rule
Set one ceiling covering plan, usage and agent-made purchases. If two consecutive months break it, downgrade scope before upgrading plan.

## Approval gate
Actions triggered from messaging still pause at needs-review for consequential steps. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Capture log with task IDs created from messages. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Third-party messages treated as your instructions.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
