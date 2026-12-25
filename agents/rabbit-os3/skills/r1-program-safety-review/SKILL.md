---
name: rabbit-os3-r1-program-safety-review
description: R1 program safety review for rabbit OS3 — use when a created program touches accounts, messages or money.
---

# rabbit OS3 skill — R1 program safety review

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a created program touches accounts, messages or money.

## Procedure

1. List every external action it can take
2. Remove or gate each one
3. Re-preview after changes

## Boundary

A program you described is still software acting in your name.

## Evidence of done

External-action list with gates, reviewed before real use.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
