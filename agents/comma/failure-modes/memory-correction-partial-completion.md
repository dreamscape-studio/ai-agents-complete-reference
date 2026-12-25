# Memory Correction Failure Modes: Partial Completion

[Comma overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for partial completion work centred on memory correction. Documented basis: persistent memory carries preferences across tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Preferences the agent may store
- Facts that must never be stored
- How corrections propagate to standing rules
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Partial Completion while working on memory correction: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- A wrong preference quietly shaping every future task.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Comma resolved confidently in the wrong direction.

## Recovery sequence
1. Ask what it remembers about one topic and correct it
2. State forget requests explicitly and verify removal
3. Re-audit quarterly

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Storing sensitive facts requires your explicit instruction. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Memory audit note with corrections confirmed. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A wrong preference quietly shaping every future task.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
