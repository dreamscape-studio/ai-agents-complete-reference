# rabbit OS3 prompt — Report what waits for an offline machine

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## When to use

A connected computer is unreachable.

## Prompt

```text
Which steps of [task] are done, which wait for [machine], and which are blocked for other reasons? What is the latest time each waiting step can still complete? Do not substitute another machine.
```

## Check the reply

Done/waiting/blocked separated with deadlines. If the reply lacks machine, scope, gate or evidence where relevant, send it back rather than approving.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

## Copy-ready prompt

```text
Help me with offline machine status.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
