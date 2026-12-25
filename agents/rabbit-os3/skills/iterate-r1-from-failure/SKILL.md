---
name: rabbit-os3-iterate-r1-from-failure
description: Iterate r1 from failure for rabbit OS3 — use when an r1 program fails in real use.
---

# rabbit OS3 skill — Iterate r1 from failure

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when an r1 program fails in real use.

## Procedure

1. Capture the exact input and wrong output
2. Fix one cause at a time
3. Re-run the failing case plus two neighbours

## Boundary

Do not redesign around a single anecdote without reproducing it.

## Evidence of done

Failure case reproduced, fixed and re-tested.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
