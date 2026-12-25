---
name: rabbit-os3-terminal-command-preview
description: Terminal command preview for rabbit OS3 — use when OS3 proposes running terminal tools on your machine.
---

# rabbit OS3 skill — Terminal command preview

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when OS3 proposes running terminal tools on your machine.

## Procedure

1. Ask for each command in plain text before it runs
2. Check for deletion, network download and permission-change verbs
3. Approve read-only inspection before any write

## Boundary

No command that deletes, overwrites, installs or changes permissions runs on a first approval.

## Evidence of done

A transcript of proposed commands with your yes/no beside each.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
