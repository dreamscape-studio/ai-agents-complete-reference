# rabbit OS3 message pack — r1 program creation messages

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Messages

```text
Preview ready: [program], one job [job], external actions [none/list], exit via [path]. Test failure cases first.
```

```text
Test result: [control] failed with [input]; expected [expected]. Fix proposed: [one change].
```

```text
Program retired: removed from device, routines checked, no leftover access found.
```

```text
Offline check: [features] work without connectivity; [features] NOT VERIFIED until tested.
```

```text
Voice phrases to confirm: [list]. Consequential actions will read back before executing.
```

## Rule

Every message names the action, amount or state it concerns; a vague status or bare approval is sent back for the missing detail.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
