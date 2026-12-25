# rabbit OS3 message pack — Approval requests OS3 should send you

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Messages

```text
Approve? Action: [exact action]. Recipient: [name]. Total: [amount incl. fees/credits]. When: [date/time TZ]. Cancellation: [terms]. Reply YES + amount, or NO.
```

```text
Checkpoint reached on [task]. Done so far: [state]. Cost so far: [amount]. Next irreversible step: [step]. Continue?
```

```text
Bulk action ready: [count] items, examples [five], riskiest [five], backup at [location]. Approve with the count to proceed.
```

```text
Call script ready for [company]: goal [goal], forbidden agreements [list], budget [minutes] of 15. Approve to dial.
```

```text
Access request: [machine/folder] for [task], expiring [time]. Narrower alternative tried: [result]. Approve or refuse?
```

## Rule

Every message names the action, amount or state it concerns; a vague status or bare approval is sent back for the missing detail.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
