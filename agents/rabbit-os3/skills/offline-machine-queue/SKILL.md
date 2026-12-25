---
name: rabbit-os3-offline-machine-queue
description: Offline machine queue for rabbit OS3 — use when a connected computer is asleep, off or travelling.
---

# rabbit OS3 skill — Offline machine queue

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a connected computer is asleep, off or travelling.

## Procedure

1. Ask os3 to state which steps wait for that machine
2. Move cloud-only steps forward
3. Set a deadline after which the task reports instead of waiting silently

## Boundary

Never assume a queued local action already happened.

## Evidence of done

A status list separating done, waiting-on-machine and blocked steps.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
