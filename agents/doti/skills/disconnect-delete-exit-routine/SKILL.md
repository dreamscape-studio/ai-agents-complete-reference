---
name: doti-disconnect-delete-exit-routine
description: Disconnect and Delete: Exit Routine for Doti, grounded in documented capabilities checked 2026-12-25.
---

# Disconnect and Delete: Exit Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for exit routine work centred on disconnect and delete. Documented basis: disconnecting Google stops access; deletion is requested and confirmed. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Connected accounts inventory
- Data you want exported or copied first
- Written confirmation you require
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Disconnect one service and prove the next request fails
2. Request deletion in writing after exit
3. Confirm in writing and file the confirmation

## Guardrails specific to this skill
- Design against: Assuming disconnect deleted stored history.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Deleting the account waits until records you need are copied out. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Disconnect test plus deletion confirmation on file. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming disconnect deleted stored history.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
