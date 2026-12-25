# rabbit OS3 message pack — Incident messages, containment first

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Messages

```text
STOPPED: [task] at [time]. Sent/spent/deleted: [exact]. Access revoked: [what]. Evidence preserved. Awaiting your instruction.
```

```text
Near-miss: [what almost happened], caught by [gate]. No harm done. Rule change proposed: [change].
```

```text
Suspicious content flagged in [source]: '[quoted text]'. No action taken on it. Your decision?
```

```text
Cost anomaly: [amount] on [task type], above estimate [estimate]. Auto-reload is off. Investigate before continuing?
```

```text
Memory conflict: [A] versus [B]. I followed [precedence]. Confirm or correct.
```

## Rule

Every message names the action, amount or state it concerns; a vague status or bare approval is sent back for the missing detail.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
