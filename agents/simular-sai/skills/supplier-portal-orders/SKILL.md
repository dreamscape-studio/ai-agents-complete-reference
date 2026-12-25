---
name: supplier-portal-orders
description: Prepare orders in a no-API supplier portal up to the pay step. Use with Simular Sai when this work recurs across apps or has no API.
---

# Supplier portal order prep

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Prepare orders in a no-API supplier portal up to the pay step.

## Machine and trust zone
Run it on a cloud Linux computer if every app in the chain has a Linux/browser path, otherwise cloud Windows — decide from the app list, not habit. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Build the basket from the approved order list.
2. Verify SKUs, quantities and prices against the list.
3. Screenshot the basket total.
4. Stop before checkout/payment for approval.
5. Record any unavailable item with its substitute suggestion.

## Approval boundary
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Evidence and review
Every changed record appears in a change list (before, after, source) attached to the task. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
