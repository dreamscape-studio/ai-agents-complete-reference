# rabbit OS3 message pack — Provider and cost messages

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Messages

```text
BYOK check: provider bills you, sees [data], key revocation stops [tasks]. Rabbit still orchestrates [parts]. Confirm to switch.
```

```text
Local-model note: [data] still leaves this computer; [items] are NOT VERIFIED. Sensitive tasks excluded until confirmed.
```

```text
Estimate before starting: [usage/credits/minutes], could rise if [drivers]. Ceiling is [amount]. Proceed?
```

```text
Free trial scored: [pass/fail per task], usage [n], minutes [n]. Evidence supports [plan/BYOK/stop].
```

```text
Renewal approaching: plan [name], ceiling usage [percent], recommendation [keep/downgrade/cancel] because [evidence].
```

## Rule

Every message names the action, amount or state it concerns; a vague status or bare approval is sent back for the missing detail.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
