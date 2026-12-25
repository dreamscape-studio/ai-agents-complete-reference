---
name: rabbit-os3-provider-data-boundary
description: Provider data boundary for rabbit OS3 — use when a model provider receives your task content.
---

# rabbit OS3 skill — Provider data boundary

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a model provider receives your task content.

## Procedure

1. List what each provider sees: prompts, files, memory, call audio
2. Check retention and training terms
3. Route sensitive tasks accordingly

## Boundary

Hybrid cloud design means local execution still exposes content to cloud services.

## Evidence of done

Provider data map with retention terms and unknowns marked.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
