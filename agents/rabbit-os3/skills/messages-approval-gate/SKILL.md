---
name: rabbit-os3-messages-approval-gate
description: Messages approval gate for rabbit OS3 — use when approvals arrive over Messages (iMessage/RCS/SMS reported).
---

# rabbit OS3 skill — Messages approval gate

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when approvals arrive over Messages (iMessage/RCS/SMS reported).

## Procedure

1. Require the approval request to restate amount, recipient and deadline
2. Reply with an explicit yes plus the amount
3. Verify the result later in the workspace

## Boundary

A bare 'ok' never approves money, bookings or sends.

## Evidence of done

Approval thread showing amount, recipient and your explicit yes.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
