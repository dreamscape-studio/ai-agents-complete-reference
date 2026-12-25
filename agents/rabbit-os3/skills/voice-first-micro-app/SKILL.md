---
name: rabbit-os3-voice-first-micro-app
description: Voice first micro app for rabbit OS3 — use when an r1 program is driven by voice.
---

# rabbit OS3 skill — Voice first micro app

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when an r1 program is driven by voice.

## Procedure

1. List exact phrases it must understand
2. Add a confirmation read-back for anything consequential
3. Design a silent fallback

## Boundary

Voice mishearing is normal; read-back is the safety net.

## Evidence of done

Phrase list with read-back for consequential actions.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
