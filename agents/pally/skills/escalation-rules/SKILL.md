---
name: pally-escalation-rules
description: Decide when Pally stops, asks or hands back to you. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Escalation Rules

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Decide when Pally stops, asks or hands back to you. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Name conditions: ambiguity, money over threshold, angry counterparty, failed twice.
2. Require escalation messages to state what was tried and what is needed.
3. Forbid retrying payments or bookings after a failure without approval.
4. Review escalations monthly for patterns worth a new rule.

## Message to send

```text
Please handle this: Decide when Pally stops, asks or hands back to you. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Pally has its own phone number and email address and can place outbound calls to businesses, documented as included in the free core. A call is still an action in your name: script it, bound it, and demand a report of who said what.

## Evidence of done

Escalations that arrive with context and a clear ask. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Silent retries after failure, especially with money, compound the original error.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
