---
name: rabbit-os3-computer-revocation-drill
description: Computer revocation drill for rabbit OS3 — use when you want proof you can cut a machine off.
---

# rabbit OS3 skill — Computer revocation drill

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you want proof you can cut a machine off.

## Procedure

1. Pick the least important connected computer
2. Revoke it
3. Confirm a task can no longer reach it
4. Reconnect only if still needed

## Boundary

Revocation must work before you trust the connection with sensitive folders.

## Evidence of done

Timed drill result: revoked, verified unreachable, decision recorded.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
