---
name: fleet-dispatch-planner
description: Split a batch of independent tasks across named machines. Use with Simular Sai when this work recurs across apps or has no API.
---

# Fleet dispatch planner

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Split a batch of independent tasks across named machines.

## Machine and trust zone
Run it on its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Group tasks by trust zone and app needs.
2. Assign each group to a named machine.
3. Respect the plan's simultaneous-machine limit.
4. Queue approvals centrally.
5. Report per-machine progress and credits.

## Approval boundary
The first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Evidence and review
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
