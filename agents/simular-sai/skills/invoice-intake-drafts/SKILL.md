---
name: invoice-intake-drafts
description: Enter supplier invoices into accounting software as drafts with discrepancy stops. Use with Simular Sai when this work recurs across apps or has no API.
---

# Invoice intake as drafts

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Enter supplier invoices into accounting software as drafts with discrepancy stops.

## Machine and trust zone
Run it on a cloud Linux computer if every app in the chain has a Linux/browser path, otherwise cloud Windows — decide from the app list, not habit. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Open each invoice in the named inbox/folder.
2. Extract vendor, number, date, line items, total and due date.
3. Create a draft/unpaid entry only.
4. Log the same fields in the tracker.
5. Queue any invoice whose total disagrees with its lines.
6. Never pay or mark paid.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
