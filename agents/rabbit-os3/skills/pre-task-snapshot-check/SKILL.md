---
name: rabbit-os3-pre-task-snapshot-check
description: Pre task snapshot check for rabbit OS3 — use when a task will modify many local files.
---

# rabbit OS3 skill — Pre task snapshot check

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a task will modify many local files.

## Procedure

1. Confirm a backup or version history exists for the target folder
2. Note its date
3. Run the task on a copy first when the change is bulk or irreversible

## Boundary

No bulk rename, move or delete without a restorable copy.

## Evidence of done

Backup location and date written in the task brief.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
