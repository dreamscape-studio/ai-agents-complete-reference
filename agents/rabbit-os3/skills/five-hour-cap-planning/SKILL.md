---
name: rabbit-os3-five-hour-cap-planning
description: Five hour cap planning for rabbit OS3 — use when short-term limits interrupt long sessions.
---

# rabbit OS3 skill — Five hour cap planning

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when short-term limits interrupt long sessions.

## Procedure

1. Split marathon tasks into resumable stages
2. Save state before each stage
3. Schedule stages across cap windows

## Boundary

A cap pause must never leave a half-sent message or half-paid order.

## Evidence of done

Stage plan with saved state and safe pause points.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
