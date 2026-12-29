# rabbit OS3 prompt — Demand an incident report

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## When to use

Something went wrong.

## Prompt

```text
Stop [task] now. Report: what happened, when, what was sent/spent/deleted, which machine and account were involved, evidence preserved, and the safest next step. Do not retry anything.
```

## Check the reply

Containment first; no retry attempted. If the reply lacks machine, scope, gate or evidence where relevant, send it back rather than approving.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

## Copy-ready prompt

```text
Help me with incident first report.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
