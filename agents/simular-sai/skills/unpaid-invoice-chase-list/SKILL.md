---
name: unpaid-invoice-chase-list
description: Build a weekly unpaid/overdue list with draft reminders, sending nothing. Use with Simular Sai when this work recurs across apps or has no API.
---

# Unpaid invoice chase list

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Build a weekly unpaid/overdue list with draft reminders, sending nothing.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Read the accounting app's unpaid view.
2. Bucket by days overdue.
3. Attach invoice number, amount and last contact date.
4. Draft a polite reminder per account in a separate column.
5. Flag disputed or part-paid items for a human.
6. Stop before any send.

## Approval boundary
The first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Evidence and review
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
