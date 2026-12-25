---
name: clinic-schedule-audit
description: Audit an appointment schedule for gaps and double-bookings. Use with Simular Sai when this work recurs across apps or has no API.
---

# Clinic schedule audit

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Audit an appointment schedule for gaps and double-bookings.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Read the named schedule view.
2. List double-bookings, unconfirmed appointments and idle gaps.
3. Draft reminder messages unsent.
4. Move no appointments.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
