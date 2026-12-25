---
name: pdf-form-filling
description: Fill recurring PDF forms from spreadsheet rows, one file per row. Use with Simular Sai when this work recurs across apps or has no API.
---

# PDF form filling from a sheet

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Fill recurring PDF forms from spreadsheet rows, one file per row.

## Machine and trust zone
Run it on a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Map each form field to its source column before starting.
2. Fill one sample and queue it for approval.
3. Then batch the rest.
4. Name outputs by the stated pattern.
5. List rows with missing data instead of leaving silent blanks.

## Approval boundary
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Evidence and review
Every changed record appears in a change list (before, after, source) attached to the task. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
