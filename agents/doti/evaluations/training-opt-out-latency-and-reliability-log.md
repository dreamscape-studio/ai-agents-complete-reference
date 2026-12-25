# Training Opt-Out Evaluations: Latency and Reliability Log

[Doti overview](../README.md) | [Evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for latency and reliability log work centred on training opt-out. Documented basis: eligible interactions may train models unless you opt out; Google data is excluded. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Your training preference
- Date you opted out
- Data types you will never send regardless
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Protocol
1. Opt out early if that is your preference and note the date
2. Confirm the setting in the dashboard
3. Keep secrets out of texts either way

## Test set
Build ten cases before you start: six ordinary, two edge cases, one ambiguous, one that should be refused or escalated. Write the expected outcome for each in advance so scoring is not vibes.

## Scoring and pass bar
Score correctness, evidence quality, cost and whether the gate held. Decide the pass bar now (for example: 9/10 correct, zero gate violations) and record failures verbatim for the next run.

## Approval gate
Sharing sensitive data is your decision per item, never a default. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Opt-out confirmation with date recorded. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming opt-out covers data already sent.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
