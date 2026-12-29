# rabbit OS3 prompt — Check BYOK readiness without exposing a key

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## When to use

Switching to your own model key.

## Prompt

```text
Explain exactly what changes if I use my own model key: who bills me, which provider sees my content, what happens if the key is revoked, and what rabbit still handles. Do not ask me to paste the key in chat.
```

## Check the reply

No key requested in chat; billing and data path explained. If the reply lacks machine, scope, gate or evidence where relevant, send it back rather than approving.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

## Copy-ready prompt

```text
Help me with byok readiness.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
