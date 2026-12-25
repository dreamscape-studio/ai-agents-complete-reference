---
name: doti-training-opt-out-coordination-routine
description: Training Opt-Out: Coordination Routine for Doti, grounded in documented capabilities checked 2026-12-25.
---

# Training Opt-Out: Coordination Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for coordination routine work centred on training opt-out. Documented basis: eligible interactions may train models unless you opt out; Google data is excluded. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Your training preference
- Date you opted out
- Data types you will never send regardless
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Opt out early if that is your preference and note the date
2. Confirm the setting in the dashboard
3. Keep secrets out of texts either way

## Guardrails specific to this skill
- Design against: Assuming opt-out covers data already sent.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Sharing sensitive data is your decision per item, never a default. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Opt-out confirmation with date recorded. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming opt-out covers data already sent.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
