# Disconnect and Delete Failure Modes: Runaway Repetition

[Doti overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for runaway repetition work centred on disconnect and delete. Documented basis: disconnecting Google stops access; deletion is requested and confirmed. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Connected accounts inventory
- Data you want exported or copied first
- Written confirmation you require
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Runaway Repetition while working on disconnect and delete: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Assuming disconnect deleted stored history.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Doti resolved confidently in the wrong direction.

## Recovery sequence
1. Disconnect one service and prove the next request fails
2. Request deletion in writing after exit
3. Confirm in writing and file the confirmation

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Deleting the account waits until records you need are copied out. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Disconnect test plus deletion confirmation on file. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming disconnect deleted stored history.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
