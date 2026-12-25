# rabbit OS3 message pack — Status updates worth receiving

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Messages

```text
[Task] done. Evidence: [confirmation/link]. Cost: [amount/credits]. Minutes: [n]. Nothing else changed.
```

```text
[Task] waiting on [machine], which is offline. Latest useful completion: [time]. No substitute machine used.
```

```text
[Task] blocked: [reason]. Options: [two]. I recommend [option] because [reason]. No action taken yet.
```

```text
Weekly summary ready: [done] tasks, [cost], [minutes] call minutes, [n] messages in your name, [n] open items.
```

```text
Limit warning: weekly allowance likely exhausted by [task]. Reserve intact for urgent work until refresh.
```

## Rule

Every message names the action, amount or state it concerns; a vague status or bare approval is sent back for the missing detail.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
