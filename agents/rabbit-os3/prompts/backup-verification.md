# rabbit OS3 prompt — Verify a backup before a risky task

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## When to use

Bulk local file changes.

## Prompt

```text
Confirm the backup for [folder]: location, date, what it includes, and how a restore would work. If you cannot confirm a restorable copy, say so plainly and stop.
```

## Check the reply

Restorable copy confirmed or task stopped. If the reply lacks machine, scope, gate or evidence where relevant, send it back rather than approving.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

## Copy-ready prompt

```text
Help me with backup verification.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
