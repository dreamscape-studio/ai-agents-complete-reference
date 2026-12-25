# Agent Incident Response Failure Modes: Missed Deadline

[Comma overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for missed deadline work centred on agent incident response. Documented basis: incidents need a rehearsed pause, revoke and review sequence. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- How to pause tasks and Loops quickly
- Revocation path per connected account
- Who must be told, and how fast
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Missed Deadline while working on agent incident response: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Continuing to debug while the agent keeps acting.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Comma resolved confidently in the wrong direction.

## Recovery sequence
1. Rehearse pausing everything in under five minutes
2. Revoke one test connection and time it
3. Write the incident note template before you need it

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Resuming after an incident requires your explicit all-clear. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Timed rehearsal record with gaps found. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Continuing to debug while the agent keeps acting.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
