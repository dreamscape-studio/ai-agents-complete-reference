---
name: doti-household-sharing-safeguard-routine
description: Household Shared Rules: Safeguard Routine for Doti, grounded in documented capabilities checked 2026-12-25.
---

# Household Shared Rules: Safeguard Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for safeguard routine work centred on household shared rules. Documented basis: individual consumers only; household use needs explicit rules. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Who may ask Doti for what
- Shared calendar and list conventions
- Private topics excluded from shared context
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Write household rules before the second person relies on it
2. Keep one canonical calendar and list
3. Review conflicts weekly

## Guardrails specific to this skill
- Design against: Two people issuing conflicting instructions to one agent.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Actions affecting the household wait for the named approver. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Household rule note both parties agreed to. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Two people issuing conflicting instructions to one agent.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
