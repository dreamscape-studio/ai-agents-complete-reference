# Household Shared Rules Failure Modes: Wrong Recipient or Target

[Doti overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for wrong recipient or target work centred on household shared rules. Documented basis: individual consumers only; household use needs explicit rules. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Who may ask Doti for what
- Shared calendar and list conventions
- Private topics excluded from shared context
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Wrong Recipient or Target while working on household shared rules: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Two people issuing conflicting instructions to one agent.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Doti resolved confidently in the wrong direction.

## Recovery sequence
1. Write household rules before the second person relies on it
2. Keep one canonical calendar and list
3. Review conflicts weekly

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Actions affecting the household wait for the named approver. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Household rule note both parties agreed to. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Two people issuing conflicting instructions to one agent.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
