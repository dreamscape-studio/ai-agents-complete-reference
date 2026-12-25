---
name: erp-status-pull
description: Extract order/inventory status from an ERP interface into a report. Use with Simular Sai when this work recurs across apps or has no API.
---

# ERP status pull

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Extract order/inventory status from an ERP interface into a report.

## Machine and trust zone
Run it on your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Navigate the ERP's named screens.
2. Filter to the stated date/status range.
3. Transcribe or export the fields listed.
4. Reconcile row counts against the ERP total.
5. Flag mismatches rather than adjusting numbers.

## Approval boundary
The first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Evidence and review
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
