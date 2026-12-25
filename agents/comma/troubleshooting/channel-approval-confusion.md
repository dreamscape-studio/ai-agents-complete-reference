# Channel Approval Confusion

[Comma overview](../README.md) | [Troubleshooting index](README.md) | [Sources](../sources.md)

## Framing
Troubleshooting for approval given in the wrong thread or unseen, in the context of Signal, Telegram, iMessage. Diagnose in the order given; stop or disconnect first if money, messages or access are actively at risk.

## Symptoms to confirm first
- What exactly happened, when, on which surface, and what did it cost in money, credits or own-key spend?
- Is anything still running, sending or spending? If yes, stop the task and revoke the relevant access before diagnosing.

## Diagnosis order
1. Task state: is it in-progress, needs-review or done, and does that match reality?
2. Gate and scope: what was approved, what scope was granted, and did Signal, Telegram, iMessage behave as documented?
3. Credits and plan: balance, expiry (no rollover), cloud runtime/storage burn, own-key metering.
4. Integration health: expired authorisation, provider-side change, or a provider app registered in your name.
5. Your instruction: ambiguity in goal, ceiling, timezone or stop condition.

## Fix and prevention
Aim for echo rule and desktop-only list restored. The recurring trap is one-word approvals of totals; write the standing rule that prevents it before reconnecting or re-running anything. Preserve confirmations, messages and timestamps as evidence, and contact the merchant or service directly about refunds or corrections.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
